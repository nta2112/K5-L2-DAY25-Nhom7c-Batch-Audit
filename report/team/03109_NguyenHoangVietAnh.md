# Báo cáo cá nhân · Nguyễn Hoàng Việt Anh (P2) — 03109

Phụ trách script: `src/batch_checks.py`, `scripts/fix_lot.py` (dùng kèm), máy chung. Lô giữ: lo3, lo4.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| T1 · Frame đo mốc đối chiếu | Script đo cost bằng IoU BEV ≥ 0,5 khớp tốt với cách đếm giữ/sửa/xóa của nhóm | pre-label 43 box → final 13 box: giữ 12, sửa 1, xóa 30 | Cần đếm thêm box bị bỏ sót (E5) bằng mắt ở CVAT — script ghép cặp không thấy vật không có box |
| Lô của tôi ở vòng 1 (lo3, lo4) | lo4 lỗi L-SIZE trên Car; lo3 sạch | lo4: 0/135 Car trong Bảng 4.3, trung vị 3,54 × 1,49 × 1,27 m | Phóng scale Car lo4 theo tỉ lệ median |
| Lô của tôi ở vòng 2 (lo1, lo2) | lo1 lệch XY cả lô; lo2 sạch | lo1 fit Car 0,51 / Cyclist 0,22, thấp nhất 6 lô | Grid-search dx/dy theo điểm trong footprint trước khi dịch |
| Lô của tôi ở vòng 3 (lo6) | lo6 L-Z đã sửa về vùng sạch | Sau dz −0,53: median đáy−đất Car −0,012 m | Còn cờ share_E2 Cyclist 0,61 — cần xem phân bố, không phải thêm dz |
| Một cảnh báo của script mà tôi cho là nhầm | L-SIZE ở mọi lô với ngưỡng tỉ lệ trong bảng < 0,7 | Lô thường chỉ có 0,51–0,69 Car nằm trong Bảng 4.3 vì model vẽ Car ngắn/hẹp sẵn | Hạ ngưỡng xuống 0,3; lo4 (0,00) vẫn tách hẳn |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Quy tắc trọng tâm điểm cho lo1/lo2 (bản đầu) | Trọng tâm điểm luôn lệch ~0,4 m theo hướng xe ở mọi lô (LiDAR chỉ thấy mặt phía cảm biến) — không tách được lô lỗi | Đã bỏ cách đo này, thay bằng tỉ lệ điểm trong footprint (`batch_rule_fit`) |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: cảnh báo L-YAW ở lo3 (Cyclist ngược 7/17 = 0,41) — tôi đã nâng ngưỡng lên 0,5 vì lô thường cũng có 0,13–0,26 và mẫu nhỏ, nhưng vẫn chưa xem camera để xác nhận; đây là chỗ script yếu nhất.

## Exit ticket

1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh: Lỗi cả lô là cùng một_PHIAS lệch lặp trên đủ nhiều box của một class để trung vị của lô tách hẳn các lô còn lại. Ví dụ L-SIZE ở lo4: trung vị Car 3,54 × 1,49 × 1,27 m ở cả ba chiều ngoài Bảng 4.3 — đo trên 135 box, không phải vài box lẻ.
2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác: Giữ khi chỉ số đã đo về vùng lô sạch. Với lo4:Trước sửa 0/135 Car trong Bảng 4.3; sau phóng scale 1,16/1,17/1,18 (giữ đáy) thì `batch_report_sau_sua.json` không còn cờ lo4. Xác minh: Cyclist lo4 (không sửa) vẫn nguyên median 1,90 × 0,68 × 1,77 m — phép sửa không phá phần còn lại.
3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu? Hold + ghi `qc_shortfall` trong `diagnosis.json`; không được tự ý Release khi mẫu QC dưới 8 box/lô.
