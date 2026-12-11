# Sửa hai hành lang nguồn và cảnh báo phủ đồng

Bản đầu `336052884683`, bản bàn giao `3cbe6ead6b32`. Bề rộng trong bảng được đo trên miền đồng liên tục giữa hai điểm kiểm của từng rail.

| Rail | Lớp | Trước | Sau | Yêu cầu |
|---|---|---:|---:|---:|
| +24 V | B.Cu | 0,601 mm | 2,140 mm | 2,000 mm |
| +5 V | In2.Cu | 4,422 mm | 5,119 mm | 5,000 mm |

Dời hai via GND từ (108,00; 13,00) tới (108,50; 13,70) mm và từ (93,00; 47,00) tới (92,30; 46,90) mm. Kiểm tra cả sáu hành lang nguồn, tiếp xúc đồng của từng via và kết nối của 177 pad GND. [Số đo](verification/rail-repair-3cbe6ead6b32/widths.json) · [Ảnh so sánh](previews/rail-repair.png)

Ba vùng GND trên B.Cu và In2.Cu đã được thu gọn biên tại phần chồng lấn. Các nhánh tách nhau được khai báo thành polygon riêng. KiCad phủ lại hai lần cho cùng SHA-256, không báo vượt giới hạn 8 vòng. DRC cả hai lần có 0 vi phạm, 0 kết nối hở và 0 sai khác với schematic. Đã kiểm tra đường hồi cho 18 net tín hiệu gần đồng thay đổi và vùng cách ly J4 trên bốn lớp. [E03](verification/rail-repair-3cbe6ead6b32/E03.json) · [J4](verification/rail-repair-3cbe6ead6b32/board-j4.json) · [DRC](fab/3cbe6ead6b32/DRC.json) · [DRC lần hai](fab/3cbe6ead6b32/DRC-repeat.json)

[Gerber hiện hành](fab/3cbe6ead6b32/Printer-Gerber.zip) · [Ảnh bốn lớp](previews/board-4-layers.png)
