# Cặp D+ và D− tại cổng USB‑B

Hai đường từ PUSB1 trước đây đều đi quá trục pad của diode bảo vệ 1,53 mm rồi vòng lại. Trên bản sửa, mỗi đường ra khỏi pad tròn theo đường chéo, đổi hướng một lần 45° rồi đi thẳng qua pad tín hiệu của diode. [Ảnh trước và sau](previews/usb-b-bend-before-after.png) · [Toàn tuyến từ jack đến CH340X](previews/ch340-usb-detail.png) · [Toàn bo bốn lớp](previews/board-4-layers.png)

| Tín hiệu | Thứ tự các chân | Chiều dài jack đến IC, trước → sau | Số lần đổi hướng từ jack đến diode, trước → sau |
|---|---|---:|---:|
| D+ | PUSB1.3 → D13.2 → U4.1 | 15,494 → 13,846 mm | 5 → 1 |
| D− | PUSB1.2 → D12.2 → U4.2 | 14,044 → 11,639 mm | 4 → 1 |

Chênh chiều dài hai dây tăng từ 1,450 lên 2,207 mm. Để đối chiếu, hướng dẫn của TI cho họ TUSB121x nêu 150 mil (3,81 mm). Phép kiểm tra tại đây đo hình học PCB. Trở kháng và chất lượng tín hiệu trên bo chế tạo cần phép đo riêng. [Hướng dẫn layout USB của TI, mục 2.04](https://www.ti.com/lit/an/swca124/swca124.pdf)

Hai tín hiệu chạy trên F.Cu, không có via tín hiệu. Thân cặp rộng 0,290 mm, khe giữa mép hai đường là 0,210 mm, đoạn tiếp cận CH340X rộng 0,240 mm. Tại vùng pad ESD, khe đồng nhỏ nhất giữa hai net là 0,205 mm. Sau khi loại vùng chừa cách điện quanh chính chân xuyên lỗ của jack, In1.Cu có đồng GND bên dưới toàn bộ bề rộng của cả hai đường. Cả D12 và D13 giữ đường xả về GND. [Số đo hình học và kết nối](verification/usb-b-geometry.json)

Đã đối chiếu tọa độ linh kiện, nhóm pad thông mạch, via, đồng các net khác và hình dạng các vùng đồng sau khi đổ lại. Phép quét biên đồng của project không đánh dấu góc nhọn nào trên hai net USB. KiCad giữ nguyên 34 lỗi DRC, 2 cảnh báo, 4 mục đối chiếu schematic–PCB và 217 kết nối chưa đi của bản trước. [DRC toàn bo](verification/motor-drc.json)
