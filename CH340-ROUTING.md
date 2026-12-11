# CH340X và ESP32-S3 · USB-01

Cặp USB trên PCB hiện hành dài 13,846 mm (D+) và 11,639 mm (D−). Bảng USB-01 bên dưới ghi nhận lần đi dây đầu tiên. [Ảnh và số đo lần sửa tại PUSB1](USB-B-REVIEW.md)

Các số đo và hình minh họa bên dưới ghi nhận mốc đi dây của khối. Đường mạch đã chỉnh sau mốc này có trong [bản rà soát bốn lớp](ROUTING-REVIEW.md).

USB-B PUSB1 nối tới U4 CH340X. U4 giao tiếp UART0 với M1 ESP32-S3-WROOM-1U ở mức logic 3,3 V. Bo có cả nút BOOT/RESET và điều khiển DTR#/RTS# từ USB.

[Bốn lớp khối USB và UART](previews/ch340-4-layers.png) · [Schematic bộ nạp](previews/ch340-schematic.png) · [Chi tiết cặp USB](previews/ch340-usb-detail.png) · [Toàn bo](previews/board-4-layers.png)

## USB-B, ESD và nguồn

| Tín hiệu | Đường đồng theo thứ tự | Chiều dài theo tim | Via tín hiệu |
|---|---|---:|---:|
| D+ | PUSB1.3 → D13.2 → U4.1 | 15,494 mm | 0 |
| D− | PUSB1.2 → D12.2 → U4.2 | 14,044 mm | 0 |
| VBUS | PUSB1.1 → D5.1 anode | 4,394 mm | 0 |

U4 xoay 180° tại chỗ và D12/D13 nằm sát đầu USB-B. Hai đường USB đi xuyên qua pad tín hiệu ESD trên F.Cu và tiến liên tục từ jack về IC. Chênh chiều dài toàn cặp là 1,450 mm. Thân cặp dùng đường rộng 0,290 mm và khe 0,210 mm. Đoạn tiếp cận U4 thu còn 0,240 mm. Với stackup JLC04161H-7628, đồng mặt 35 µm, khoảng cách F.Cu–In1.Cu 0,2104 mm, mô hình tiết diện cho khoảng 89,8 Ω vi sai. Giá trị thiết kế danh định là 90 Ω. Số đo trên bo và coupon chế tạo chưa có. [Hướng dẫn USB của TI](https://www.ti.com/lit/an/swca124/swca124.pdf)

Đường hồi của cặp nằm ở In1.Cu. Tại mỗi pad tín hiệu xuyên lỗ của USB-B, plane chừa khoảng cách điện quanh lỗ. Kiểm tra hình chiếu theo tim xác nhận toàn bộ phần còn lại có đồng GND bên dưới. D12.1/D13.1 dẫn tới GND bằng via ngắn riêng. PUSB1.4 và hai chân vỏ chung GND theo schematic.

VBUS đi trên F.Cu, rộng 0,90 mm tới SS34 D5. Cathode D5.2 nối rail +5 V. U4.7 (VCC) và U4.10 (V3) dùng 3,3 V theo cấu hình WCH. C56 và C57 lần lượt nằm tại hai nhánh cấp này. Cả hai tụ 100 nF có đường GND ngắn. KiCad xác nhận GND của USB, U4, C13/C14, BOOT/RESET và M1 nằm trong cùng nhóm kết nối.

## UART0 và chế độ nạp

| Tín hiệu trên schematic | Chiều dữ liệu | Chiều dài | Via |
|---|---|---:|---:|
| RX | U4.8 TXD → M1.36 RXD0 / GPIO44 | 70,63 mm | 2 |
| TX | M1.37 TXD0 / GPIO43 → U4.9 RXD | 77,72 mm | 2 |

UART dùng F.Cu ở hai đầu và B.Cu cho thân đường. Chiều dài mỗi hướng được đo độc lập. Các via GND liên kết lớp tham chiếu ở vùng chuyển lớp. Ở chỗ giao với nhánh cấp +5 V cho IC2, đường hồi có đồng GND trên In1.Cu. [Phép đo tham chiếu UART](verification/ch340-uart.json) · [Sơ đồ chân module Espressif](https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf)

R28 đổi từ 33 Ω sang **4,7 kΩ**, nối chân 5 CTS# và chân 6 TNOW/DTR# để chọn chế độ DTR# push-pull của CH340X. R134 **1 kΩ** nối tiếp từ chân 6 tới GPIO0. Nút S1 vẫn kéo trực tiếp GPIO0 xuống GND. Khi DTR# đang cao và người dùng nhấn S1, dòng qua R134 khoảng 3,3 mA ở nguồn 3,3 V. Khi DTR# kéo thấp, với R39 10 kΩ kéo lên, mức tĩnh tính lý tưởng tại GPIO0 khoảng 0,30 V. [Datasheet WCH, mục 5.3](https://www.wch-ic.com/downloads/CH340DS1_PDF.html)

U4.4 RTS# kéo EN xuống qua D6, anode tại EN và cathode tại RTS#. S2 kéo trực tiếp EN xuống GND. R40 10 kΩ và C16 1 µF tạo hằng số thời gian danh định 10 ms. Đường BOOT và RESET hoạt động độc lập. Phần mềm giữ RTS# ở mức thấp sẽ giữ ESP32 ở trạng thái reset. Chiều dài đồng cộng tất cả các nhánh EN là 111,66 mm. Trên bo mẫu, kiểm tra máy tính nhận cổng USB, nạp bằng esptool và đo EN/GPIO0 ngay tại M1. Với nguồn 3,3 V, Espressif yêu cầu EN xuống tối đa 0,825 V trong ít nhất 50 µs để reset. [Yêu cầu reset ESP32-S3](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html#chip-power-up-and-reset-timing)

## Kiểm tra bản giao

Sau refill, KiCad xác nhận nhóm pad trên cả 10 net tín hiệu/VBUS của khối. Đối chiếu schematic chỉ có bốn ánh xạ pad thay đổi, gồm hai chân R134 mới và hai chân chuyển từ IO0 sang CH340_DTR. Cấu hình BOOT đã cập nhật trên schematic, PCB và BOM. Tất cả nhóm pad đã nối ở ETH-02 giữ liên tục. Đã kiểm lại sáu hành lang nguồn, đồng của cặp W5500 và vùng cấm plane dưới MagJack. Kết quả đo đường hồi tại cả 20 tổ hợp tín hiệu/lớp của Ethernet trùng bản ETH-02. [Đường hồi Ethernet](verification/ch340-ethernet-reference.json)

Toàn bo còn 282 kết nối chưa đi, giảm từ 317. DRC còn 34 lỗi và 2 cảnh báo kế thừa. Trong đó, 8 lỗi ở U4 liên quan khe giữa hai pad MSOP liền kề là 0,15 mm so với clearance 0,20 mm của project. Bốn cảnh báo đối chiếu schematic–PCB liên quan thuộc tính BOM của TP1–TP4. ERC còn 33 lỗi và 906 cảnh báo, không phát sinh mục mới. KiCad xuất 260 thân linh kiện. Kiểm tra 33670 cặp hộp bao 3D theo model danh định cho thấy không có cặp chồng lấn. [DRC](verification/ch340-drc.json) · [ERC](verification/ch340-erc.json) · [Kiểm tra kết nối và nguồn](verification/ch340-routing.json) · [Khoảng cách 3D](verification/3d-spacing.json)
