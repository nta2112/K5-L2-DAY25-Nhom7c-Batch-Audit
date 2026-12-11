# Báo cáo cá nhân · Nguyễn Trường An (P1) — 03110

Phụ trách hướng dẫn: kế hoạch kiểm định, mã lỗi, luật quyết định, nguyên nhân gốc; `decision.md`, `diagnosis.json`. Lô giữ: lo1, lo2.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| T1 · Frame đo mốc đối chiếu | Pre-label tiết kiệm công thật nhưng chỉ ở box điểm cao: sửa 43 box pre-label thành 13 box final tốn 9,5 so với 13 nếu vẽ mới (tiết kiệm 27%) | 30/43 box bị xóa đều có pp_score ≤ 0,68; 12 box giữ nguyên | Cần xác nhận lại 10 box đầu trong CVAT tại lớp (báo cáo T1 dùng nhãn final Day 24 làm mốc) |
| Lô của tôi ở vòng 1 (lo1, lo2) | lo1 có lỗi cả lô L-XY; lo2 sạch | lo1: điểm trong footprint Car 0,51 (n=123) thấp nhất 6 lô; lo2 không chỉ số nào vượt ngưỡng | Đo dx/dy từng box lo1 trước khi dịch cả lô |
| Lô của tôi ở vòng 2 (lo6) | lo6 lỗi L-Z toàn lô | Đáy − mặt đất Car +0,52 m (n=117); 71% Car dính E2 | Dịch dz −0,53 rồi đo lại trung vị |
| Lô của tôi ở vòng 3 (lo5) | lo5 không có lỗi cả lô trên class đủ mẫu | Không cảnh báo cấp lô; Pedestrian n=10 có 7/10 dính E2 nhưng mẫu quá nhỏ | Soi 2 box Pedestrian nếu còn lượt |
| Một cảnh báo của script mà tôi cho là nhầm | Lần chạy đầu cả 6 lô đều bị cờ (15 cảnh báo) | Ngưỡng kế hoạch (REF_BASE lệch > 0,25 m; tỉ lệ trong Bảng 4.3 < 0,7) quá chặt so với phân bố thật của model | Việt Anh (P2) đã hiệu chỉnh ngưỡng theo phân bố 6 lô, chỉ còn 3 lô bị cờ |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Box Cyclist lo1 (nhóm s01f29) tưởng chỉ lệch XY | Sau dịch XY, median đáy−đất Cyclist lo1 còn +0,315 m so với 0,03–0,12 ở lô sạch | Đã thêm dz −0,15 riêng Cyclist lo1 |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: ban đầu tôi định quyết Rework cho lo6 vì `batch_report_sau_sua.json` vẫn cờ `share_E2` Cyclist 0,61. Đổi sang Release sau khi đo lại thấy trung vị đã về +0,025 m (giữa phân bố lô sạch) — phần dư là độ rộng phân bố ước lượng mặt đất (IQR 0,68), không phải lệch hệ thống.

## Exit ticket

1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh: Lỗi cả lô lặp cùng một kiểu trên phần lớn box của một class trong lô, lỗi một box lẻ chỉ xuất hiện rải rác. Ví dụ L-Z ở lo6: trung vị (đáy box − mặt đất) của Car là +0,518 m trên n=117 box và 71% Car dính E2, trong khi lô sạch lo3 chỉ có median +0,065 m. Đo trên toàn lô thì tự tách được.
2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác: Giữ phép sửa khi chỉ số đã đo trở về vùng của các lô sạch và không phá chỉ số khác. Với lo6: trước sửa median đáy−đất Car +0,518 m, sau dz −0,53 còn −0,012 m; xác minh trên box Cyclist (không dùng để tính dz chính): +0,555 → +0,025 m. Nếu median lệch ngược quá vùng sạch thì hoàn tác.
3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu? Chọn Hold (không đủ mẫu để kết luận), ghi `qc_shortfall` vào `diagnosis.json` của lô đó và giữ Hold tới lúc nộp; quyết định ghi kèm số box thực tế trong `decision.md`.
