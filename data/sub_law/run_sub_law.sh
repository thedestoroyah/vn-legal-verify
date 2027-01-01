#!/bin/bash
# Kế hoạch 8, Task 8: b1, b1_wide, b4, b4_xn trên kho cũ (sub-law-old) rồi kho mở rộng (sub-law-new), bằng bốn khoá Gemini miễn phí (khoảng 1.300 lượt gọi;
# b4_xn dùng lại cache của b4, thêm khoảng 50 lượt mỗi kho). Chạy từ main sau 15:00; hết quota (mã 3) thì hôm sau chạy lại đúng lệnh này, phần đã xong được bỏ qua.
cd "$(dirname "$0")/../.." || exit 1
[ -f data/sub_law/freeze.json ] || { echo "DỪNG: 32 tình huống chưa được duyệt và đóng băng (Task 7)"; exit 1; }
one(){ # tag, thư mục kho (rỗng là kho mặc định), cấu hình
  local K rc=3
  for K in LLM_API_KEY3 LLM_API_KEY1 LLM_API_KEY2 LLM_API_KEY_OLD; do
    ( set -a; . ./.env; set +a; export LLM_API_KEY=${!K} LLM_MIN_INTERVAL=4.3 LLM_MAX_RETRIES=3 LLM_CALL_TIMEOUT=25 PYTHONPATH=. LEGAL_CORPUS=$2
      nice -n 10 .venv/bin/python -m legal_verify.run --config "$3" --split locked --allow-locked --tau 0 --cases data/sub_law/cases.jsonl --tag "$1" ); rc=$?
    [ $rc -eq 3 ] || return $rc   # 3 là hết quota hoặc lỗi API: thử khoá kế
  done
  return $rc
}
for run in "sub-law-old|" "sub-law-new|data/sub_law/kho"; do
  for c in b1 b1_wide b4 b4_xn; do
    echo "=== ${run%%|*}/$c $(date '+%F %T')"
    one "${run%%|*}" "${run#*|}" "$c"; rc=$?
    [ $rc -eq 0 ] || { echo "DỪNG ở ${run%%|*}/$c, mã thoát $rc"; exit $rc; }
  done
done
echo "=== XONG $(date '+%F %T')"
