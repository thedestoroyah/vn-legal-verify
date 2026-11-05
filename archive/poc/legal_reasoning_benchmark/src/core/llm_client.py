"""
Mô-đun quản lý giao tiếp đa nguồn với Mô hình Ngôn ngữ Lớn (LLM).
Hỗ trợ chuyển đổi giữa Gemini API (có Rate Limiter 15 RPM), Local LLM Endpoint và Replay Mode.
"""

import os
import time
from typing import Optional, Dict, Any
from google import genai
from google.genai import types
from openai import OpenAI
from configs.config import get_gemini_api_key, DEFAULT_MODEL_NAME, DEFAULT_TEMPERATURE, RATE_LIMIT_RPM


class RateLimiter:
    """
    Bộ điều tiết tốc độ gọi API nhằm đảm bảo không vượt quá ngưỡng RPM quy định.
    """

    def __init__(self, max_requests_per_minute: int = 15) -> None:
        """
        Khởi tạo bộ giới hạn tốc độ.

        Args:
            max_requests_per_minute (int): Số lượng yêu cầu tối đa cho phép trong 1 phút.
        """
        self.interval = 60.0 / max_requests_per_minute
        self.last_call_timestamp = 0.0

    def wait_if_needed(self) -> None:
        """
        Tạm dừng thực thi nếu khoảng cách giữa hai lần gọi chưa đủ thời gian an toàn.
        """
        current_time = time.time()
        elapsed = current_time - self.last_call_timestamp
        if elapsed < self.interval:
            sleep_duration = self.interval - elapsed
            time.sleep(sleep_duration)
        self.last_call_timestamp = time.time()


class UnifiedLLMClient:
    """
    Lớp điều phối gọi mô hình ngôn ngữ duy nhất cho toàn bộ hệ thống thực nghiệm.
    Tuân thủ nguyên tắc Single Responsibility và hỗ trợ kiểm thử linh hoạt.
    """

    def __init__(
        self,
        backend: str = "gemini",
        model_name: str = DEFAULT_MODEL_NAME,
        temperature: float = DEFAULT_TEMPERATURE,
        api_key: Optional[str] = None,
        local_base_url: str = "http://localhost:11434/v1",
        replay_cache: Optional[Dict[str, str]] = None
    ) -> None:
        """
        Khởi tạo client kết nối LLM.

        Args:
            backend (str): Nền tảng thực thi ('gemini', 'local', hoặc 'replay').
            model_name (str): Tên định danh mô hình.
            temperature (float): Tham số kiểm soát tính ngẫu nhiên (mặc định 0.0).
            api_key (Optional[str]): Khóa API xác thực.
            local_base_url (str): Đường dẫn API endpoint cho mô hình cục bộ.
            replay_cache (Optional[Dict[str, str]]): Bảng cache phản hồi phục vụ tái lập đối chứng nhanh.
        """
        self.backend = backend.lower()
        self.model_name = model_name
        self.temperature = temperature
        self.rate_limiter = RateLimiter(max_requests_per_minute=RATE_LIMIT_RPM)
        self.replay_cache = replay_cache or {}

        if self.backend == "gemini":
            resolved_key = api_key or get_gemini_api_key()
            self.gemini_client = genai.Client(api_key=resolved_key)
        elif self.backend == "local":
            self.local_client = OpenAI(
                base_url=local_base_url,
                api_key=api_key or "local-no-key-required"
            )
        elif self.backend == "replay":
            pass
        else:
            raise ValueError(f"Unsupported backend: {self.backend}. Choose 'gemini', 'local', or 'replay'.")

    def generate(self, prompt: str, system_prompt: Optional[str] = None, cache_key: Optional[str] = None) -> str:
        """
        Thực hiện sinh văn bản phản hồi từ LLM theo backend đã chọn.

        Args:
            prompt (str): Nội dung prompt đầu vào.
            system_prompt (Optional[str]): Chỉ dẫn hệ thống định hình vai trò mô hình.
            cache_key (Optional[str]): Khóa tra cứu nếu chạy ở chế độ replay.

        Returns:
            str: Nội dung câu trả lời hoàn chỉnh từ mô hình.
        """
        if self.backend == "replay":
            if cache_key and cache_key in self.replay_cache:
                return self.replay_cache[cache_key]
            # Thử tìm kiếm theo prompt
            if prompt in self.replay_cache:
                return self.replay_cache[prompt]
            return "[Replay Cache Miss] No pre-recorded response."

        if self.backend == "gemini":
            return self._generate_gemini(prompt, system_prompt)
        return self._generate_local(prompt, system_prompt)

    def _generate_gemini(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """
        Gửi yêu cầu tới Gemini API kèm kiểm soát giới hạn 15 RPM.
        """
        self.rate_limiter.wait_if_needed()
        try:
            config = types.GenerateContentConfig(
                temperature=self.temperature,
                system_instruction=system_prompt if system_prompt else None
            )
            response = self.gemini_client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=config
            )
            return response.text.strip() if response.text else ""
        except Exception as error:
            print(f"[ERROR] Gemini API call failed: {str(error)}")
            return ""

    def _generate_local(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """
        Gửi yêu cầu tới Local LLM (Ollama/vLLM) qua chuẩn OpenAI-compatible.
        """
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        try:
            response = self.local_client.chat.completions.create(
                model=self.model_name,
                messages=messages,
                temperature=self.temperature,
                seed=42
            )
            return response.choices[0].message.content.strip()
        except Exception as error:
            print(f"[ERROR] Local LLM call failed: {str(error)}")
            return ""