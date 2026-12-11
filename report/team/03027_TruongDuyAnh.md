# Báo cáo cá nhân · Trương Duy Anh (P3) — 03027

Phụ trách nhật ký: `audit_log.csv`, `fix_log.csv`, ngân sách 40 lượt; `model_defect_report.md`, phiếu lỗi; làm T1. Lô giữ: lo5.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| T1 · Frame đo mốc đối chiếu | Pre-label tiết kiệm 27% công sửa nhưng vẽ thừa nhiều ở điểm thấp | 43 box pre-label → 13 box final (giữ 12, sửa 1, xóa 30); công 9,5 so với 13 nếu vẽ mới | Xác nhận 10 box đầu trong CVAT khi máy chạy CVAT |
| Lô của tôi ở vòng 1 (lo5) | lo5 không có lỗi cả lô kết luận được | Không cảnh báo trên class đủ ≥ 20 box; Pedestrian n=10 có 7/10 dính E2 | Mẫu quá nhỏ — 2 box Pedestrian nếu còn lượt |
| Lô của tôi ở vòng 2 (lo3, lo4) | lo4 L-SIZE trên Car đã sửa; lo3 sạch | lo4 phóng scale 1,16/1,17/1,18 → hết cờ | lo3 Cyclist ngược hướng 0,41 cần xem camera |
| Lô của tôi ở vòng 3 (lo1, lo2) | lo1 đã dịch XY + chỉnh Cyclist dz, hết cờ | fit Car 0,51 → qua ngưỡng; lo2 sạch | lo1: kiểm tra thêm box E6 (ít điểm) có phải box ma không |
| Một cảnh báo của script mà tôi cho là nhầm | E6 (ít hơn 5 điểm) không đồng nghĩa box ma | Car xa/bị che ở lô sạch cũng dính E6 (lo5: 10 box) | QC chấm E6 chỉ khi kèm dấu hiệu khác |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Box p2 (Car, s01f47) ở T1 tưởng giữ nguyên | Bản final sửa chiều dài 3,69 → 3,82 m — box điểm cao vẫn có thể sai kích thước nhẹ | Không tin tuyệt đối vào pp_score khi kiểm kích thước |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: lo6 sau sửa vẫn bị script cờ `share_E2` Cyclist 0,61. Lúc đầu tôi định ghi Rework, nhưng đối chiếu thấy trung vị đã về +0,025 m (giữa vùng lô sạch 0,03–0,12) — phần dư là độ rộng phân bố của ước lượng mặt đất, nên nhóm chọn Release và ghi rõ lý do trong `decision.md`.

## Exit ticket

1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh: Lỗi cả lô lặp trên phần lớn box của một class nên đo được bằng trung vị toàn lô. Ví dụ L-Z ở lo6: 71% Car dính E2 và median đáy−đất +0,518 m (n=117) — một box lẻ dính E2 thì không nói lên gì.
2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác: Giữ khi chỉ số về vùng lô sạch. Với lo1: fit median Car 0,480 → 0,691 sau dịch (−0,4; +0,4); xác minh trên Cyclist (class không dùng để chọn tham số chính): 0,224 → 0,376, cùng chiều cải thiện.
3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu? Hold, ghi `qc_shortfall` vào `diagnosis.json`, và không sửa `qc.csv` để né — số box thực tế ghi trong `decision.md`.
