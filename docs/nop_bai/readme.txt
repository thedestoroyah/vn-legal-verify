KHUNG TỰ KIỂM CHỨNG ĐA TÁC NHÂN NHẰM GIẢM THIỂU HALLUCINATION CỦA MÔ HÌNH NGÔN NGỮ LỚN
TRONG SUY LUẬN VĂN BẢN QUY PHẠM PHÁP LUẬT VIỆT NAM

Khóa luận tốt nghiệp - Đề tài LV047 - Khoa Công nghệ Thông tin, Trường Đại học Tôn Đức Thắng
Sinh viên: Phạm Huỳnh Quốc Đạt (52300098)
Giảng viên hướng dẫn: PGS.TS. Lê Anh Cường

Chương trình trả lời tình huống pháp luật bằng sáu cấu hình (B0, B1, B1+, B2, B3, B4), chấm
câu trả lời và tính các bảng, hình ở Chương 5. Đây là mã thực nghiệm, không phải công cụ tư
vấn pháp luật.


1. NỘI DUNG THƯ MỤC
-------------------
  legal_verify/        mã nguồn
    pipelines/         sáu cấu hình và bốn biến thể loại bỏ khối của B4
    debate.py          khối 2: tranh luận ba tác nhân, hai vòng
    verify.py          khối 3: kiểm trích dẫn và kiểm từng mệnh đề
    hierarchy.py       khối 4: kiểm luật chung với luật chuyên ngành
    refine.py          khối 5: sửa theo danh sách lỗi
    scoring/, score.py bộ chấm bốn tầng
    analysis/          kiểm định và biểu đồ
  tests/               kiểm thử tự động (pytest)
  data/cases/          150 tình huống (28 phát triển, 122 kiểm thử) và mã băm đóng băng
  data/agreement/      mẫu chấm tay để đo độ khớp của giám khảo
  docs/thesis/         bốn script tính số liệu bổ sung và vẽ Hình 5.1
  vendor/vn-legal-qa/  kho 5 văn bản luật, bộ truy xuất và client gọi mô hình, dùng lại từ
                       dự án công nghệ thông tin (làm cùng Hoàng Sinh Hùng)
  results.zip          câu trả lời và điểm của mọi lần chạy nêu trong khóa luận
  chroma_db.zip        chỉ mục vector đã nạp sẵn

Không kèm: khóa API, môi trường ảo, bộ đệm, mô hình BGE-M3 và bge-reranker-v2-m3 (tự tải ở
lần chạy đầu).


2. CÀI ĐẶT (Python 3.14, chạy tại thư mục này)
----------------------------------------------
  python -m venv .venv
  source .venv/bin/activate                 (Windows: .venv\Scripts\Activate.ps1)
  pip install torch==2.14.1 --index-url https://download.pytorch.org/whl/cpu
  pip install -r requirements.txt

Chạy kiểm thử, không cần khóa API, mô hình hay chỉ mục:
  python -m pytest -q


3. TÍNH LẠI SỐ LIỆU TRONG KHÓA LUẬN (không cần khóa API)
--------------------------------------------------------
Giải nén results.zip tại thư mục này, rồi:

  Bảng 5.6-5.9, 5.11, 5.14, 5.15 và Hình 5.2-5.5 (ghi vào results/locked-v1/analysis/; cảnh
  báo thiếu b1_wide, b4_v2, b4_v2x là bình thường, ba cấu hình này nằm ở tag khác):
    python -m legal_verify.analysis --split locked --tag locked-v1
  Bảng 5.5 (tập phát triển): có sẵn trong results/dev-v3/analysis/analysis.md
  Bảng 5.13 (số lỗi E1-E5): có sẵn trong results/locked-v1/summary.md
  Bảng 5.10, 5.12, 5.16 và số liệu từng khối của B4:
    python docs/thesis/locked_stats.py
  Bảng 5.17, 5.18 (B1 dùng đoạn trích của B2; k = 11):
    python -m legal_verify.analysis.extra --split locked --main-tag locked-v1 --extra-tag locked-v1-x
    python -m legal_verify.analysis.k11 --split locked --k11-tag locked-v1-k11
        --rejudge-tags locked-v1-j2 --ref-tags locked-v1,locked-v1-x      (viết trên một dòng)
  Bảng 5.19, 5.20 (Qwen4-35B-A3B; thêm -sua vào tên tag để có kết quả sau khi sửa hai câu hỏng JSON):
    python -m legal_verify.analysis.model2 --split locked --tag locked-q4 --ref-tags locked-v1-j2
  Bảng A.1, A.2 (gpt-oss-120b):
    python -m legal_verify.analysis.model2 --split locked --tag locked-m2 --ref-tags locked-v1-j2
  Bảng 5.21 (bản rút gọn của B4), viết trên một dòng:
    python -m legal_verify.analysis.lean --split locked --out locked-q4
        --runs "Qwen=locked-q4,Gemini=locked-v1-j2,gpt-oss=locked-m2,Gemini + Qwen=locked-v1-j2:b4_v2x"
  Các số hậu kiểm khác ở Chương 5:
    python -m docs.thesis.audit_stats
  Bảng 5.4 (độ khớp của giám khảo):
    python -m legal_verify.agreement report --file data/agreement/claims_dat_graded.csv


4. CHẠY LẠI THỰC NGHIỆM (cần khóa API)
--------------------------------------
Cần khóa Gemini (mô hình trả lời) và khóa DeepSeek (giám khảo), RAM trống từ 6 GB; không cần
GPU. Lần đầu tải vài GB mô hình truy xuất.

  cp .env.example .env                      (điền LLM_API_KEY và JUDGE_API_KEY)
  giải nén chroma_db.zip vào vendor/vn-legal-qa/

  python -m legal_verify.run --config b4 --split dev --tag thu-nghiem --tau 0
  python -m legal_verify.score --split dev --tag thu-nghiem --configs b4

Câu trả lời ghi ở results/thu-nghiem/b4/answers.jsonl, kèm vết của từng khối. Dừng giữa chừng
thì chạy lại đúng lệnh, câu đã xong được bỏ qua. B4 tốn khoảng 13 lượt gọi mô hình mỗi tình
huống. Đổi prompt, mã hoặc tham số thì dùng --tag mới. Nhà cung cấp có thể đã đổi phiên bản mô
hình, nên chạy lại có thể cho số khác một ít so với khóa luận.
