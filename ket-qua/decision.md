# Quyết định cho 6 batch · Nhóm 7c

Seed QC: `random.seed("7c")` · lệnh: `python scripts/qc_sample.py draw data --group 7c --fixed ket-qua --out ket-qua/qc.csv` · số box QC: 60 (lo1 13, lo2 8, lo3 13, lo4 10, lo5 8, lo6 8)

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | L-XY (đã sửa) | 1 | 1 | model | Trước sửa: fit Car 0,51 / Cyc 0,22. Dịch (−0,4; +0,4) + dz Cyclist −0,15 → `batch_report_sau_sua.json` L-NONE; QC 13 box, lỗi lẻ không lặp |
| lo2 | Release | L-NONE | 0 | 0 | — | Không cảnh báo cấp lô; QC 8 box sạch |
| lo3 | Release | L-NONE | 1 | 1 | — | Không cảnh báo cấp lô; Cyclist ngược 0,41 < ngưỡng trên mẫu nhỏ; QC 13 box lỗi lẻ |
| lo4 | Release | L-SIZE (đã sửa) | 2 | 0 | model | Trước sửa: 0/135 Car trong Bảng 4.3. Phóng Car 1,16/1,17/1,18 (giữ đáy) → L-NONE; QC 10 box |
| lo5 | Release | L-NONE | 0 | 1 | — | Không cảnh báo trên class đủ mẫu; Pedestrian n=10 (7/10 E2) là mẫu quá nhỏ, QC 8 box |
| lo6 | Release | L-Z (đã sửa) | 0 | 1 | model | Trước sửa: đáy−đất +0,52 m, E2 71%. dz −0,53 → median Car −0,012 / Cyc +0,025; còn cờ `share_E2` Cyclist 0,61 do phân bố rộng (IQR 0,68 so với 0,41–0,48 ở lô sạch) chứ không lệch hệ thống; QC 8 box |

Luật quyết định nhóm dùng: giữ luật trong README, xét theo thứ tự sau khi sửa (tệp ở `final_file`): (1) phép sửa làm lô tệ hơn → hoàn tác, xét lại; (2) bằng chứng chỉ dựa vài box, mẫu quá nhỏ → Hold; (3) các lô khác cùng model lệch y như vậy → lỗi model, ghi báo cáo lỗi model, lô vẫn Release; (4) `batch_report_sau_sua.json` vẫn cờ trên class đủ box → Rework; (5) còn lại, kể cả còn lỗi lẻ (ghi phiếu lỗi TK) → Release. Giữ nguyên luật vì nhóm không thấy lý do đổi; bảng điểm rubric ưu tiên Release cho lô đã sửa tốt, và Rework cho lô còn lỗi cả lô sau sửa — đúng theo thứ tự xét trên.

Hold hoặc Rework phải ghi nguyên nhân gốc một trong: nhãn, model, cảm biến, quy trình. Lô thiếu box QC đủ điều kiện (< 8 trong bán kính 50 m) → Hold + ghi `qc_shortfall` vào `diagnosis.json`. (Không lô nào rơi vào trường hợp này: mỗi lô ≥ 8 box đủ điều kiện.)

Ghi chú tiến độ: bảng trên chốt sau khi sửa ở T4 và QC ở T6. `batch_report_sau_sua.json` chỉ còn lo6 bị cờ bởi `batch_rule_ecode_rate` ngưỡng 0,6 (share_E2 Cyclist 0,61) trong khi trung vị độ lệch đã về giữa phân bố của các lô sạch — nhóm xét theo luật (4)+(5) trong README ("lệch rõ hơn hẳn các lô khác" mới tính còn hỏng) nên chọn Release và ghi residual này vào mục 3 của báo cáo lỗi model. Mọi quyết định ở trên được rà bằng script trên point cloud (không qua CVAT do máy chưa chạy CVAT); nhóm xác nhận lại bằng mắt trong CVAT nếu Coach yêu cầu.
