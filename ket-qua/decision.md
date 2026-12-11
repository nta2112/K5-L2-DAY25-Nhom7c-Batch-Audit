# Quyết định cho 6 batch · Nhóm 7c

Seed QC: `random.seed("7c")` · lệnh: `python scripts/qc_sample.py draw data --group 7c --fixed ket-qua --out ket-qua/qc.csv` · số box: <điền sau khi rút mẫu, mục tiêu ≥ 60, mỗi lô ≥ 8>

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | | | | | | |
| lo2 | | | | | | |
| lo3 | | | | | | |
| lo4 | | | | | | |
| lo5 | | | | | | |
| lo6 | | | | | | |

Luật quyết định nhóm dùng: giữ luật trong README, xét theo thứ tự sau khi sửa (tệp ở `final_file`): (1) phép sửa làm lô tệ hơn → hoàn tác, xét lại; (2) bằng chứng chỉ dựa vài box, mẫu quá nhỏ → Hold; (3) các lô khác cùng model lệch y như vậy → lỗi model, ghi báo cáo lỗi model, lô vẫn Release; (4) `batch_report_sau_sua.json` vẫn cờ trên class đủ box → Rework; (5) còn lại, kể cả còn lỗi lẻ (ghi phiếu lỗi TK) → Release. Giữ nguyên luật vì nhóm không thấy lý do đổi; bảng điểm rubric ưu tiên Release cho lô đã sửa tốt, và Rework cho lô còn lỗi cả lô sau sửa — đúng theo thứ tự xét trên.

Hold hoặc Rework phải ghi nguyên nhân gốc một trong: nhãn, model, cảm biến, quy trình. Lô thiếu box QC đủ điều kiện (< 8 trong bán kính 50 m) → Hold + ghi `qc_shortfall` vào `diagnosis.json`.
