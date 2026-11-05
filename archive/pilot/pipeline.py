"""
Pilot 3-pipeline: Direct LLM / Naive RAG / Multi-Agent RAG
============================================================
Dung model Gemini 3.1 Flash-Lite, gioi han 15 request/phut (da tu throttle).

Cach dung:
  1. pip install google-genai scikit-learn numpy
  2. Lay API key tai https://aistudio.google.com/apikey
     roi set bien moi truong: export GEMINI_API_KEY="..."
  3. Dien noi dung dieu luat vao corpus.json
  4. python pipeline.py
  5. Ket qua xuat ra results.csv
"""

import os
import json
import csv
import time
from google import genai
from google.genai import types
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------- CẤU HÌNH ----------
# Khoi tao Gemini Client truc tiep tu google-genai SDK
client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)
MODEL = "gemini-3.1-flash-lite"
TOP_K = 3               # so dieu luat lay ra moi lan retrieval

# ---------- RATE LIMIT (15 request/phut) ----------
RATE_LIMIT_RPM = 15
MIN_INTERVAL = 60.0 / RATE_LIMIT_RPM + 0.5  # +0.5s dem an toan
_last_call_time = [0.0]  # dung list de mutate trong ham


def _throttle():
    """
    Gioi han toc do goi API de khong vuot qua 15 RPM.

    Input:
        Khong co.

    Output:
        None.
    """
    elapsed = time.monotonic() - _last_call_time[0]
    if elapsed < MIN_INTERVAL:
        time.sleep(MIN_INTERVAL - elapsed)
    _last_call_time[0] = time.monotonic()


CORPUS_PATH = "corpus.json"     # danh sach dieu luat: [{"id":..., "dieu_luat":..., "noi_dung":...}]
CASES_PATH = "pilot_cases.json" # danh sach 20 cau hoi: [{"id":..., "group":..., "question":...}]
OUTPUT_PATH = "results.csv"


# ---------- LOAD DỮ LIỆU ----------
def load_json(path):
    """
    Doc du lieu tu file JSON.

    Input:
        path (str): Duong dan den file JSON.

    Output:
        dict hoac list: Du lieu doc tu file JSON.
    """
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# ---------- RETRIEVAL (TF-IDF, khong can embedding API) ----------
class SimpleRetriever:
    """
    Lop tim kiem van ban phap luat su dung TF-IDF va Cosine Similarity.
    """

    def __init__(self, corpus):
        """
        Khoi tao bo retriever voi tap corpus van ban.

        Input:
            corpus (list): Danh sach cac dieu luat kem noi dung.

        Output:
            None.
        """
        self.corpus = corpus
        texts = [c["noi_dung"] for c in corpus]
        self.vectorizer = TfidfVectorizer()
        self.matrix = self.vectorizer.fit_transform(texts)

    def retrieve(self, query, k=TOP_K):
        """
        Tim kiem k dieu luat lien quan nhat toi cau hoi.

        Input:
            query (str): Cau hoi hoac truy van.
            k (int): So luong dieu luat can lay ra.

        Output:
            list: Danh sach cac dieu luat phu hop nhat.
        """
        q_vec = self.vectorizer.transform([query])
        sims = cosine_similarity(q_vec, self.matrix)[0]
        top_idx = sims.argsort()[::-1][:k]
        return [self.corpus[i] for i in top_idx]


# ---------- GỌI LLM (co rate limit + retry khi bi 429) ----------
def call_llm(prompt, temperature=0.3, max_retries=3):
    """
    Goi Gemini API de sinh cau tra loi voi co che throttle va retry khi bi rate limit.

    Input:
        prompt (str): Noi dung cau lenh gui toi model.
        temperature (float): Do sang tao cua model (mac dinh 0.3).
        max_retries (int): So lan thu lai toi da khi gap loi rate limit (mac dinh 3).

    Output:
        str: Chuoi van ban phan hoi tu model.
    """
    for attempt in range(max_retries):
        _throttle()
        try:
            resp = client.models.generate_content(
                model=MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=temperature
                )
            )
            return resp.text.strip() if resp.text else ""
        except Exception as e:
            msg = str(e)
            if "429" in msg or "rate" in msg.lower() or "resource_exhausted" in msg.lower():
                wait = 15 * (attempt + 1)  # backoff tang dan: 15s, 30s, 45s
                print(f"Rate limit reached, waiting {wait}s before retrying...")
                time.sleep(wait)
                continue
            raise
    raise RuntimeError("API call failed after multiple attempts. Please check API key or quota.")


# ---------- PIPELINE 1: DIRECT LLM ----------
def direct_llm(question):
    """
    Pipeline 1: Tra loi truc tiep bang LLM khong dung tai lieu bo tro (Direct LLM).

    Input:
        question (str): Cau hoi phap ly can giai dap.

    Output:
        dict: Ket qua gom cau tra loi va danh sach dieu luat trich xuat (rong).
    """
    prompt = (
        f"Bạn là trợ lý pháp lý. Trả lời câu hỏi sau, trích dẫn điều luật cụ thể nếu có:\n\n"
        f"Câu hỏi: {question}"
    )
    answer = call_llm(prompt)
    return {"answer": answer, "retrieved_articles": []}


# ---------- PIPELINE 2: NAIVE RAG ----------
def naive_rag(question, retriever):
    """
    Pipeline 2: Tra loi cau hoi ket hop tim kiem van ban phap luat don gian (Naive RAG).

    Input:
        question (str): Cau hoi phap ly can giai dap.
        retriever (SimpleRetriever): Bo truy xuat tai lieu phap luat.

    Output:
        dict: Ket qua gom cau tra loi va danh sach ma dieu luat duoc truy xuat.
    """
    docs = retriever.retrieve(question, k=TOP_K)
    context = "\n\n".join(f"{d['dieu_luat']}: {d['noi_dung']}" for d in docs)
    prompt = (
        f"Dựa trên các điều luật sau, trả lời câu hỏi. Trích dẫn rõ điều luật bạn dùng:\n\n"
        f"--- Văn bản luật ---\n{context}\n\n"
        f"--- Câu hỏi ---\n{question}"
    )
    answer = call_llm(prompt)
    return {"answer": answer, "retrieved_articles": [d["dieu_luat"] for d in docs]}


# ---------- PIPELINE 3: MULTI-AGENT RAG (debate don gian, 1 vong) ----------
def multi_agent_rag(question, retriever, n_agents=3):
    """
    Pipeline 3: Mo hinh Multi-Agent RAG voi co che tranh luan va tong hop y kien.

    Input:
        question (str): Cau hoi phap ly can giai dap.
        retriever (SimpleRetriever): Bo truy xuat tai lieu phap luat.
        n_agents (int): So luong agent tham gia tra loi doc lap (mac dinh 3).

    Output:
        dict: Ket qua gom cau tra loi chot cuoi cung va danh sach cau tra loi cua cac agent.
    """
    # Buoc 1: moi agent chay naive RAG doc lap
    agent_answers = []
    for i in range(n_agents):
        result = naive_rag(question, retriever)
        agent_answers.append(result["answer"])

    # Buoc 2: dua cac cau tra loi cho nhau, yeu cau phan bien va chot ket luan
    joined = "\n\n".join(f"Agent {i+1}: {a}" for i, a in enumerate(agent_answers))
    debate_prompt = (
        f"Dưới đây là {n_agents} câu trả lời độc lập cho cùng một câu hỏi pháp lý. "
        f"Hãy so sánh, chỉ ra điểm khác biệt hoặc mâu thuẫn giữa các câu trả lời, "
        f"rồi đưa ra MỘT kết luận cuối cùng, có trích dẫn điều luật cụ thể.\n\n"
        f"Câu hỏi gốc: {question}\n\n"
        f"{joined}\n\n"
        f"Kết luận cuối cùng của bạn:"
    )
    final_answer = call_llm(debate_prompt, temperature=0.2)
    return {"answer": final_answer, "agent_answers": agent_answers}


# ---------- MAIN ----------
def main():
    """
    Ham thuc thi chinh chay ca 3 pipeline tren tap du lieu kiem thu va xuat ra file CSV.

    Input:
        Khong co.

    Output:
        None.
    """
    corpus = load_json(CORPUS_PATH)
    cases = load_json(CASES_PATH)
    retriever = SimpleRetriever(corpus)

    rows = []
    for case in cases:
        qid, group, question = case["id"], case["group"], case["question"]
        print(f"Running case {qid} ({group})...")

        r1 = direct_llm(question)
        r2 = naive_rag(question, retriever)
        r3 = multi_agent_rag(question, retriever)

        rows.append({
            "id": qid, "group": group, "question": question,
            "pipeline": "Direct LLM", "answer": r1["answer"], "retrieved": ""
        })
        rows.append({
            "id": qid, "group": group, "question": question,
            "pipeline": "Naive RAG", "answer": r2["answer"],
            "retrieved": "; ".join(r2["retrieved_articles"])
        })
        rows.append({
            "id": qid, "group": group, "question": question,
            "pipeline": "Multi-Agent RAG", "answer": r3["answer"], "retrieved": ""
        })

    with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "group", "question", "pipeline", "answer", "retrieved"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nDone! Results saved to {OUTPUT_PATH}.")


if __name__ == "__main__":
    main()

