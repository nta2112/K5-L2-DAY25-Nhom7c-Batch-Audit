# Quyết định cho 6 batch · Nhóm 7c

Seed QC: `random.seed("7c")` · lệnh: `python scripts/qc_sample.py draw data --group 7c --fixed ket-qua --out ket-qua/qc.csv` · số box QC: chờ rút mẫu lúc T6 (mục tiêu ≥ 60, mỗi lô ≥ 8)

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Rework | L-XY | — (chưa rút mẫu) | — | model | Điểm trong footprint: Car 0,51 (n=123) < ngưỡng 0,6; Cyclist 0,22 (n=69) < 0,3; lô khác Car 0,73–0,89 (`batch_report.json`, `batch_rule_fit`) |
| lo2 | Release | L-NONE | — | — | — | Không cảnh báo cấp lô sau hiệu chỉnh ngưỡng (`script_note.md` mục 2) |
| lo3 | Release | L-NONE | — | — | — | Không cảnh báo cấp lô; Cyclist quay ngược 0,41 dưới ngưỡng 0,5, mẫu nhỏ, cần camera xác nhận |
| lo4 | Rework | L-SIZE | — | — | model | Trung vị Car 3,54 × 1,49 × 1,27 m ngoài Bảng 4.3 cả 3 chiều; 0/135 box trong bảng; lô khác ~4,0 × 1,73 × 1,50 |
| lo5 | Release | L-NONE | — | — | — | Không cảnh báo trên class đủ mẫu; Pedestrian n=10 (quá nhỏ), 7/10 dính E2 cần soi 2 box |
| lo6 | Rework | L-Z | — | — | model | Đáy − mặt đất: Car +0,52 m (n=117), Cyclist +0,55 m (n=56); tỉ lệ E2 Car 0,71 |

Luật quyết định nhóm dùng: giữ luật trong README, xét theo thứ tự sau khi sửa (tệp ở `final_file`): (1) phép sửa làm lô tệ hơn → hoàn tác, xét lại; (2) bằng chứng chỉ dựa vài box, mẫu quá nhỏ → Hold; (3) các lô khác cùng model lệch y như vậy → lỗi model, ghi báo cáo lỗi model, lô vẫn Release; (4) `batch_report_sau_sua.json` vẫn cờ trên class đủ box → Rework; (5) còn lại, kể cả còn lỗi lẻ (ghi phiếu lỗi TK) → Release. Giữ nguyên luật vì nhóm không thấy lý do đổi; bảng điểm rubric ưu tiên Release cho lô đã sửa tốt, và Rework cho lô còn lỗi cả lô sau sửa — đúng theo thứ tự xét trên.

Hold hoặc Rework phải ghi nguyên nhân gốc một trong: nhãn, model, cảm biến, quy trình. Lô thiếu box QC đủ điều kiện (< 8 trong bán kính 50 m) → Hold + ghi `qc_shortfall` vào `diagnosis.json`.

Ghi chú tiến độ: bảng trên điền trước giờ lab từ `batch_report.json` (script của Việt Anh). Cả 6 lô chưa sửa (`final_file` trống, chưa có `lo<n>_fixed.json`) nên 3 lô bị cờ tạm quyết Rework theo luật (4); số lỗi `chinh`/`nang` điền sau khi rút mẫu QC ở T6, và quyết định phải rà lại sau khi sửa ở T4 — nếu sửa xong hết lỗi cả lô thì đổi sang Release trước khi khóa.
