# Báo cáo cá nhân · Đinh Trường Phong (P4) — 03126

Phụ trách QC: rút mẫu và tổng hợp `qc.csv`, `decision.md` (phần QC), slide `present.pdf`, tổng hợp `group_report.md`. Do bận nên ủy quyền An (P1) chạy QC và chốt số liệu thay; phần việc dưới đây là kết quả đã tổng hợp từ `qc.csv`/`decision.md`. Lô giữ: lo6.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| T1 · Frame đo mốc đối chiếu | Pre-label rẻ hơn vẽ mới 27% nhưng phải kiểm ở box điểm thấp | 30/43 box bị xóa, pp_score ≤ 0,68 | Cần xem lại 10 box đầu trong CVAT để xác nhận phần đo bằng script |
| Lô của tôi ở vòng 1 (lo6) | lo6 lỗi L-Z cả lô | Đáy−đất Car +0,52 m (n=117), E2 71% | Dịch dz −0,53 và đo lại |
| Lô của tôi ở vòng 2 (lo5) | lo5 không có lỗi cả lô kết luận được | Không cảnh báo cấp lô; Pedestrian n=10 mẫu nhỏ | Soi 2 box Pedestrian nếu còn lượt |
| Lô của tôi ở vòng 3 (lo3, lo4) | lo4 đã sửa L-SIZE; lo3 sạch | lo4 hết cờ sau phóng scale; lo3 QC 13 box chỉ lỗi lẻ | lo3 Cyclist ngược 0,41 cần camera xác nhận |
| Một cảnh báo của script mà tôi cho là nhầm | Cờ `batch_rule_ecode_rate` lo6 sau sửa (share_E2 Cyclist 0,61) | Trung vị đã về +0,025 m, nhưng ngưỡng 0,6 bắt cả phân bố rộng của ước lượng mặt đất | Giữ Release theo luật README (không còn lệch hệ thống) |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Box Car lo4 (nhóm s02f06) ở vòng 3 | Trước sửa median ngoài Bảng 4.3 cả 3 chiều; sau phóng 1,16/1,17/1,18 mới vào bảng | Kiểm kích thước cả khi pp_score cao |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: slide 4 ghi quyết định lo6 là Release dù script vẫn cờ — tôi giữ quyết định này vì trung vị độ lệch đã nằm giữa các lô sạch (0,03–0,12 m), nhưng vẫn ghi rõ residual trong `decision.md` để Coach phản biện; nếu Coach coi share_E2 là "còn hỏng" thì đây là điểm tôi chấp nhận rủi ro.

## Exit ticket

1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh: Lỗi cả lô lặp đều trên cả class nên trung vị toàn lô lệch hẳn. Ví dụ L-XY ở lo1: tỉ lệ điểm trong footprint Car 0,51 (n=123) so với 0,73–0,89 ở lô sạch — một box lẻ lệch tâm không tạo ra chênh lệch trung vị kiểu này.
2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác: Giữ khi chỉ số về vùng lô sạch trên cả class đã sửa lẫn class đối chứng. Với lo4: tỉ lệ Car trong Bảng 4.3 từ 0/135 → qua ngưỡng và `batch_report_sau_sua.json` L-NONE; Cyclist lo4 không sửa vẫn bình thường (1,90 × 0,68 × 1,77 m).
3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu? Hold + ghi `qc_shortfall` trong `diagnosis.json` (mục của lô đó), giữ Hold tới `submit-d25`; QC vẫn chấm hết số box có thật và ghi số thực tế vào `decision.md`.
