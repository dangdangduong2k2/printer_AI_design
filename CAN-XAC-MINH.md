# Bảng cần xác minh — bo máy in

Ngày 11/12/2026. PCB `1dd7e38f1314`. **29/36 quy tắc đạt, 6 mục bỏ qua theo quyết định của người dùng, chỉ còn E12 cần xác minh.** [Ma trận 36 quy tắc](verification/pcb-rules-current.csv). [Kiểm tra IO0 và IO6 sau khi đổ đồng](IO0-IO6.md). [Cập nhật mặt top, overlay và Gerber](TOP-GND-OVERLAY.md).

| Rule | Vị trí | Cần xác nhận | Link đối chiếu |
| --- | --- | --- | --- |
| E12 | USB, Ethernet | Xưởng xác nhận trở kháng theo kích thước đường và stackup 4 lớp 1,6 mm thực tế. | [Ma trận theo phiên bản](verification/pcb-rules-current.csv) |

## Các mục đã bỏ qua cho bo máy in

E10 (tải thực), M02 (cổng và vỏ), M03 (trụ trái), M05 (khoảng hở lắp ráp), C03 (cáp P1) và C05 (thử cảm biến). [Quyết định của bo](PCB_DECISIONS.md).

## Mã linh kiện đã duyệt ngày 11/12/2026

Q2/Q4 dùng S8550 2TY, Q3 dùng S8050 J3Y. SOT-23, chân 1=B, 2=E, 3=C khớp footprint. Đã duyệt mã và kiểm xuất lại từ schematic.

L1 chốt CDRH104 / 1038-220 của Thế Giới IC, 22 µH, IDC 2,9 A theo datasheet CDRH104R. Hai tâm pad cách nhau 9 mm. Đạt ở phạm vi chọn linh kiện. [BOM hiện hành](bom-current.csv) · [Datasheet L1](datasheets/TGIC-CDRH104R.pdf).
