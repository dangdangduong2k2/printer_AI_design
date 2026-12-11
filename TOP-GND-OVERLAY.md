# GND mặt trên, nhãn cổng và hành lang +5 V

PCB ngày 11/12/2026. Từ `3560457b3cd0` đến `1dd7e38f1314`.

- F.Cu có thêm polygon GND, diện tích đồng đã đổ 6045.9 mm². Đã kiểm các vùng đồng đều tiếp xúc đồng GND hiện hữu, 177/177 pad GND cùng cụm. Vùng cách ly J4 giữ nguyên cả bốn lớp. M1 dùng ESP32-S3-WROOM-1U có đầu anten ngoài.
- Đã căn P7 GAP1 LED, P8 GAP1 RX, P5 GAP2, P6 RIBBON và H1 PRINTHEAD ở Y = 113,8 mm. Đã xóa 18 đối tượng in mặt sau. Gerber B.Silkscreen không có nét, flash hay vùng in. [Ảnh chữ mặt trước](previews/ports-aligned.png).
- Đã mở rộng cục bộ polygon +5 V trên In2.Cu cạnh via IO0 và dời hai via GND stitching. Giữ nguyên mọi đoạn tín hiệu và mọi via IO0. Bề rộng hành lang liên tục giữa hai điểm kiểm trên rail tăng từ 1.339 lên 3.236 mm, yêu cầu 3 mm. Đủ 6/6 hành lang nguồn đã duyệt. [Số đo](verification/top-ground-overlay/5V-width.json) · [Ảnh so sánh](previews/5V-IO0.png).
- Đã kiểm đường hồi của các net đi qua vùng sửa là IO0, IO2, IO6, Gap1 và TX2. [Đường hồi](verification/top-ground-overlay/E03.json). [Vùng cách ly J4](verification/top-ground-overlay/board-j4.json).
- Hai lần đổ đồng cho cùng SHA-256. KiCad cảnh báo đạt giới hạn 8 vòng lặp. Cả hai lần DRC đều 0 vi phạm, 0 kết nối hở và 0 sai khác schematic–PCB. [DRC sau khi đổ](fab/1dd7e38f1314/DRC.json) · [DRC lần hai](fab/1dd7e38f1314/DRC-refill.json).

[Gerber ZIP](fab/1dd7e38f1314/Printer-Gerber.zip) · [BOM JLC](fab/1dd7e38f1314/Printer-BOM-JLC.csv) · [CPL](fab/1dd7e38f1314/Printer-CPL-JLC.csv) · [Ảnh đủ bốn lớp](previews/board-4-layers.png).
