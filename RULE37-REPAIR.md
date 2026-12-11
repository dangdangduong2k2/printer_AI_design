# Bo máy in · kết quả sau sửa

**87/87 vị trí cũ qua phép đo sau refill.** KiCad báo 0 mục DRC, 0 kết nối hở, 0 sai khác schematic–PCB và 0 mục ERC trên bốn sheet.

PCB kiểm tra: `334195c81583a48ac7a7eb776cfb8b78cd8b51b3d781bd674129821599dc26a5`.

[Ảnh toàn bo bốn lớp](previews/board-4-layers.png) · [U1 trước và sau](previews/rule37-u1.png) · [87 vị trí và ảnh đối chiếu](verification/rule37/geometry/87-vi-tri-sau-sua.csv) · [Bảng 37 rule](verification/rule37/37-rule.csv)

## E03 · Đường hồi GND cho DIR và PULSE

Đã sửa đường hồi GND của hai tín hiệu khối motor. Tổng chiều dài tim dây thiếu GND trên lớp đối chiếu giảm ở DIR từ 44,510 xuống 0,000 mm và PULSE từ 11,670 xuống 0,000 mm. Ngoài vùng cách điện quanh chân và via của chính tín hiệu, GND phủ cả bề rộng hai đường dây. Các lần đổi lớp đều có đường hồi cục bộ nối về GND chính trên đồng sau khi đổ lại. Có thêm 25 via GND. Đã đối chiếu đủ 23 lần đổi lớp của DIR và PULSE. Đường đi mới dài hơn để giữ đường hồi GND. DIR từ 126,946 lên 181,519 mm, từ 7 lên 13 via tín hiệu. PULSE từ 114,213 lên 181,839 mm, từ 6 lên 10 via tín hiệu. Chưa đo dạng sóng tại driver trên bo thật. Hai nhánh 3,3 V cấp các điện trở kéo được nối trên B.Cu. Nhánh diode 5 V có hành lang In2.Cu rộng liên tục 3,00 mm. Nhánh logic U8 và H1 chân 17 dùng polygon F.Cu dài 3,780 mm, rộng 0,800 mm và hai via Ø0,60/0,30 mm ở mỗi đầu.

[Ảnh đối chiếu hai tín hiệu](previews/e03-motor.png) · [Bảng đo GND](verification/rule37/e03-motor.json) · [Kiểm tra E08e trên bản hiện tại](verification/rule37/e08e-sau-sua-motor.json)

[DIR và PULSE trên bốn lớp đồng](previews/e03-motor-4-lop.png)

## E08e · Lần rút gọn trước

Ảnh và bảng đo sau đây thuộc phiên bản PCB 11574c6dc138. Theo E08e, đi thẳng khi hướng vào pad, khoảng hở và yêu cầu điện cho phép. Đợt rà xét bao phủ 855 nhánh của 170 net trên bốn lớp đồng. Đã rút gọn 28 nhánh thuộc 22 net, giảm từ 139 xuống 81 góc bẻ và giảm tổng chiều dài 9,53 mm. Có 24 nhánh sửa trên F.Cu, ba trên In2.Cu và một trên B.Cu. Hình đối chiếu cho thấy đường GAP1 từ R111 chân 2 tới RV4 chân 3 giảm từ bốn góc xuống hai. Giữ các góc cần cho lối vào pad, khoảng hở với đồng khác net, mặt phẳng tham chiếu và hình học ghép cặp USB. Bảng bên dưới ghi số góc và chiều dài trước, sau cho từng nhánh.

[Ảnh đối chiếu trước và sau](previews/e08e-rut-gon.png)

[Tải bảng số đo](verification/rule37/e08e-rut-gon.csv)

| Net | Lớp | Đầu 1 | Đầu 2 | Bề rộng (mm) | Góc trước | Góc sau | Dài trước (mm) | Dài sau (mm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| /OPTICAL DIGITAL SENSORS/G1_LED_A | F.Cu | R111.2 | RV4.3 | 0.2 | 4 | 2 | 7.8191 | 7.5921 |
| /OPTICAL DIGITAL SENSORS/G1_LED_A | F.Cu | RV4.3 | RV4.2 | 0.2 | 2 | 0 | 4.2921 | 3.5921 |
| /W5500_CLK | B.Cu | via (43.5, 43) | via (56.1, 31.83) | 0.2 | 7 | 3 | 17.8536 | 17.5607 |
| /CL | F.Cu | U9.10 | via (64.75, 64.125) | 0.2 | 4 | 2 | 4.6797 | 4.6138 |
| /Gap2 | F.Cu | via (38.25, 73.25) | R32.2 | 0.2 | 3 | 1 | 4.9993 | 4.8528 |
| /ONE16-BIT IO EXPANDER/SPARE5 | F.Cu | via (55.875, 65.5) | U9.18 | 0.2 | 5 | 3 | 4.1734 | 3.8752 |
| /OPTICAL DIGITAL SENSORS/G1_SET | F.Cu | R110.1 | RV1.2 | 0.2 | 4 | 2 | 7.1936 | 7.1936 |
| /OPTICAL DIGITAL SENSORS/G2_LED_A | F.Cu | R114.2 | RV5.3 | 0.2 | 4 | 2 | 7.8191 | 7.5921 |
| /OPTICAL DIGITAL SENSORS/G2_LED_A | F.Cu | RV5.3 | RV5.2 | 0.2 | 2 | 0 | 4.2921 | 3.5921 |
| /OPTICAL DIGITAL SENSORS/RB_LED_A | F.Cu | R117.2 | RV6.3 | 0.2 | 8 | 6 | 15.6915 | 15.6915 |
| /OPTICAL DIGITAL SENSORS/RB_LED_A | F.Cu | RV6.3 | RV6.2 | 0.2 | 2 | 0 | 4.2921 | 3.5921 |
| /OPTICAL DIGITAL SENSORS/RB_LED_ADJ | F.Cu | R117.1 | RV6.1 | 0.2 | 10 | 8 | 19.6695 | 19.6695 |
| /OPTICAL DIGITAL SENSORS/RB_SET | F.Cu | R116.1 | RV3.2 | 0.2 | 4 | 2 | 7.1936 | 7.1936 |
| Net-(D3-A) | F.Cu | J3.1 | D3.1 | 0.65 | 8 | 6 | 24.9278 | 23.6839 |
| Net-(Q2-C) | F.Cu | Q2.3 | R20.2 | 0.2 | 4 | 2 | 3.2692 | 2.7919 |
| Net-(Q3-B) | F.Cu | R22.2 | R18.1 | 0.2 | 4 | 2 | 5.9522 | 5.8423 |
| Net-(U13-IN+) | F.Cu | R101.2 | R102.1 | 0.2 | 8 | 6 | 7.0488 | 6.9024 |
| Net-(U13-IN+) | F.Cu | R101.2 | U13.3 | 0.2 | 4 | 2 | 4.1778 | 3.9801 |
| Net-(U13-OUT) | F.Cu | U13.1 | R102.2 | 0.2 | 8 | 6 | 7.911 | 7.343 |
| Net-(U14-IN+) | F.Cu | R104.2 | R105.1 | 0.2 | 8 | 6 | 7.0488 | 6.9024 |
| Net-(U14-IN+) | F.Cu | R104.2 | U14.3 | 0.2 | 4 | 2 | 4.1778 | 3.9801 |
| Net-(U14-OUT) | F.Cu | R32.1 | U14.1 | 0.2 | 4 | 2 | 6.4076 | 6.1806 |
| Net-(U14-OUT) | F.Cu | U14.1 | R105.2 | 0.2 | 8 | 6 | 7.911 | 7.343 |
| Net-(U15-IN+) | F.Cu | R107.2 | U15.3 | 0.2 | 4 | 2 | 4.1778 | 3.9801 |
| Net-(U15-OUT) | F.Cu | R38.1 | U15.1 | 0.2 | 4 | 2 | 6.4076 | 6.1806 |
| /IO7 | In2.Cu | via (35.75, 37.5) | via (42.25, 31) | 0.2 | 2 | 0 | 9.3388 | 9.1924 |
| /W5500_CS | In2.Cu | via (40, 42.25) | via (43, 36.75) | 0.2 | 4 | 2 | 6.8462 | 6.7426 |
| 3.3VA | In2.Cu | via (45.7, 21.0875) | J4.12 | 0.3 | 6 | 4 | 25.5321 | 23.9167 |

## Kết quả theo từng rule

| Mã | Bản trước | Bản này | Căn cứ |
|---|---|---|---|
| E01 | Vi phạm | Đạt trong phạm vi kiểm | 0 net tách cụm. GND có 177/177 số chân trong cụm chính. Đã lần VSENSE từ R1/R2 tới U1.4, ENA từ R82/R83 tới U1.5 và nhánh GND của D1, C9/C10, U1 và đầu in H1. |
| E02 | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | Sửa vòng cấp và hồi của U1 trước khi nối các khối cảm biến, USB Host, RS-232 và I/O. Bảy rail dương được kiểm lại bằng nhóm pad vật lý. |
| E03 | Vi phạm | Chờ xác minh | Đã sửa đường hồi GND của hai tín hiệu khối motor. Tổng chiều dài tim dây thiếu GND trên lớp đối chiếu giảm ở DIR từ 44,510 xuống 0,000 mm và PULSE từ 11,670 xuống 0,000 mm. Ngoài vùng cách điện quanh chân và via của chính tín hiệu, GND phủ cả bề rộng hai đường dây. Các lần đổi lớp đều có đường hồi cục bộ nối về GND chính trên đồng sau khi đổ lại. Có thêm 25 via GND. Đã đối chiếu đủ 23 lần đổi lớp của DIR và PULSE. Đường đi mới dài hơn để giữ đường hồi GND. DIR từ 126,946 lên 181,519 mm, từ 7 lên 13 via tín hiệu. PULSE từ 114,213 lên 181,839 mm, từ 6 lên 10 via tín hiệu. Chưa đo dạng sóng tại driver trên bo thật. Hai nhánh 3,3 V cấp các điện trở kéo được nối trên B.Cu. Nhánh diode 5 V có hành lang In2.Cu rộng liên tục 3,00 mm. Nhánh logic U8 và H1 chân 17 dùng polygon F.Cu dài 3,780 mm, rộng 0,800 mm và hai via Ø0,60/0,30 mm ở mỗi đầu. Các khối khác còn điểm đối chiếu GND gần nhất cần xác minh, gồm /STB1 (14,843 mm), /W5500_IRQ (0,056 mm). |
| E04 | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | 6/6 hành lang tồn tại sau khi thu biên đồng vào nửa bề rộng kiểm tra, gồm +24 V và VH 2 mm, VMOTOR 1,2 mm, +5 V 5/3 mm và +3,3 V 1 mm. |
| E04b | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | Đo 98 via thuộc chín cụm ở cả hai lớp. Tỷ lệ tiếp xúc đặc nhỏ nhất của vành sau khi trừ lỗ khoan là 98.53%. Xem via-cong-suat.csv. |
| E04c | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | Đối chiếu phần đồng Q1 B.Cu và các vai nguồn với 87 tọa độ ban đầu. Giao trục và cụm via được đo trên biên đồng hợp nhất sau refill. |
| E05 | Vi phạm | Đạt trong phạm vi kiểm | 63/63 chân GND của tụ về cụm GND chính. C9/C10, diode hồi D1, chân GND và pad tản nhiệt U1 có đường hồi cục bộ. Vòng dòng trên bo thật chưa đo. |
| E05a | Vi phạm | Đạt trong phạm vi kiểm | Phép cắt pad nguồn C13.2, C14.2 lần lượt với biên 0,05 mm kiểm thứ tự cấp tới M1.2. Đối chiếu cụm VIN U1 và hai nhánh nguồn U3 qua C26, C50. |
| E07 | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | Hai miền của L4 và F1 có net riêng; kiểm short và nhóm pad trên PCB đã đổ đồng. |
| E08a | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | Quét nút đổi hướng và các điểm giao trên cả bốn lớp. Phân biệt chỗ rẽ tự do với tim dây nằm trong pad/via. |
| E08b | Vi phạm | Đạt trong phạm vi kiểm | 8/8 vị trí được nêu ban đầu đã qua phép đo. Kiểm hai phía ngã T trên đồng đã hợp nhất. 0 vị trí thuộc mã này do bộ quét vai/góc vuông nhận diện trên bản cuối. |
| E08c | Vi phạm | Đạt trong phạm vi kiểm | 23/23 vị trí được nêu ban đầu đã qua phép đo. Kiểm các cổ chuyển pad/via và tiết diện nối. Phép quét độc lập góc nhọn tại các tiếp giáp còn 0 ứng viên. 0 vị trí thuộc mã này do bộ quét vai/góc vuông nhận diện trên bản cuối. |
| E08d | Vi phạm | Đạt trong phạm vi kiểm | 54/54 vị trí được nêu ban đầu đã qua phép đo. Quét lại các vai pad vuông trên cả bốn lớp, kể cả các trace mới. 0 vị trí thuộc mã này do bộ quét vai/góc vuông nhận diện trên bản cuối. |
| E08e | Vi phạm | Đạt trong phạm vi kiểm | 2/2 vị trí được nêu ban đầu đã qua phép đo. D2.2 và P2.1 đi vào pad bằng hành lang trực tiếp; so tim dây trước và sau. Đề xuất cũ tại R46.2 nằm trên đoạn D2 đã thay. C31.2 giữ trục và hai vai đã duyệt. Đường tắt vào M1.8 và U3.14 bẻ ngay trong land. Đường tắt C2.1 sẽ bỏ các điểm nối nhánh nguồn. Đợt này đã rà lại 865 nhánh trên bốn lớp. Những phương án bỏ góc còn lại ở cặp USB làm giảm chiều dài ghép cặp. 0 vị trí thuộc mã này do bộ quét vai/góc vuông nhận diện trên bản cuối. |
| E09 | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | Đối chiếu U12.20 tới C41 4,7 µF và U12.22 tới C40 10 nF. VREG U3.24 cấp C51 và hai nhánh kéo đúng net nội. |
| E10 | Còn mở | Chờ xác minh | Đầu vào tối đa khoảng 24 V / 2 A. Cần dòng pha motor, tải đầu in theo số dot/duty và phép đo sụt áp, nhiệt ở tải lớn nhất. |
| E11 | Vi phạm | Đạt trong phạm vi kiểm | Đấu dây trực tiếp 24 net nội khối trong schematic. Có kết quả số nhóm dây trước/sau tại verification/rule37-schematic.json. Toàn project có 0 mục ERC. |
| E12 | Vi phạm | Đạt trong phạm vi kiểm | Khe RX+–EXRES1 0,542 mm, yêu cầu 0,508 mm. USB Host gồm D+ 84,942 mm và D− 84,942 mm, tổng 0 via tín hiệu. Đường từ điện trở nối tiếp về pad module dài nhất 2,618 mm. Trở kháng thực cần kiểm soát tại xưởng với stackup đã chọn. |
| E13 | Vi phạm | Chờ xác minh | Đã nối lại cả 19 pad của nguồn analog W5500. CS, RST, MOSI, MISO và CLK có GND lớp đối chiếu xuyên suốt ngoài antipad. Riêng IRQ còn 0,055 mm ở mép via tín hiệu. Khoảng này được In1.GND phủ trọn, với via GND đổi lớp cách 0,636 mm. Diện tích plane nguồn/GND trong vùng cấm biến áp là 0 mm² trên cả bốn lớp. Giữ mục chuyển tiếp này chờ xác minh cao tần. |
| M01 | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | Biên 120 × 115 mm, bốn lớp, 266 footprint mặt trên. Giữ hai lỗ gá M3. |
| M02 | Còn mở | Chờ xác minh | Vị trí sáu cổng và mặt bích DB9 theo mốc CAD. Hành trình cắm/rút và chiều cao công tắc SW1 cần kiểm với vỏ. |
| M03 | Còn mở | Chờ xác minh | Hai lỗ Ø3,2 ở (17; 20) và (115,5; 29,7) mm. Tâm lỗ trái Y=20 mm cần đo trên trụ thật. |
| M05 | Còn mở | Chờ xác minh | Kiểm 33670 cặp hộp bao 3D danh định, 0 cặp có khả năng giao. Kiểm thao tác sau khi lắp vỏ vẫn cần mẫu. |
| M07 | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | Rà chữ của linh kiện dời vị trí, đối chiếu tên cổng và pinout. Kết quả silkscreen nằm trong DRC chuẩn. |
| M08 | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | Đã xuất VRML 260 thân linh kiện và kiểm lưới 3D. Bốn TP và hai lỗ là đặc tính của bo. Các model minh họa theo danh mục của project. |
| C01 | Còn mở | Chờ xác minh | Đối chiếu schematic–PCB ở KiCad, 0 sai khác. AOD407 đúng G/D/S theo hồ sơ. Cần mã mua chính xác để xác minh biến thể Q2–Q4. |
| C02 | Vi phạm | Chờ xác minh | Đã thống nhất RV1–RV7 là 3386P, IC1/IC2 là AMS1117-3.3, cập nhật BOM và thư viện. L1 do TGIC bán dưới tên OEM. PDF AIT ghi 2,9 A cho 22 µH. Bảng của Sumida ghi bão hòa điển hình 3,60 A và tăng nhiệt điển hình 2,80 A cho mã có dung sai khác. Cần mã hãng của lô hàng và dòng đỉnh/RMS thực tế qua L1 để chốt tải. |
| C03 | Còn mở | Chờ xác minh | P1 F-FPC1M12P-B310 và P2–P8 HY2.0 đứng xuyên lỗ giữ pinout đã duyệt. Cần đối chiếu FFC và các đầu ghép trên mẫu thật. |
| C05 | Vi phạm | Chờ xác minh | 24/24 net cảm biến được kiểm có một cụm. Các đầu ra số GAP1/GAP2/ribbon tới M1.17/.18/.4. Ngưỡng quang khi kéo nhãn 60 mm/s cần thử với giấy và ribbon thật. |
| C06 | Vi phạm | Đạt trong phạm vi kiểm | 11/11 điện trở thay biến trở đã thông tới đúng chân RV tương ứng ở cả hai đầu. Giữ phương án DNP đã duyệt. |
| C07 | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | TCA9535 dùng ba trở kéo địa chỉ, địa chỉ 0x26. TB6600 nhận STEP/DIR trực tiếp. Đối chiếu các net điều khiển với native connectivity. |
| V01 | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | Dùng kicad, pcb-routing và pcb-verify. Các phép đo dựa trên file KiCad, dữ liệu đồng đã refill, netlist và hình học thực của pad. |
| V02 | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | KiCad báo 0 mục DRC, 0 kết nối hở, 0 sai khác schematic–PCB, 0 mục ERC. Bật thêm năm kiểm tra tùy chọn trên bản sao cho 1 mục (1 × footprint_type_mismatch). Cảnh báo nhận dạng footprint U1 do các lỗ tản nhiệt mạ xuyên ở pad bụng của gói TI PowerPAD gắn mặt. |
| V03 | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | Giữ 37 rule và cấu hình DRC của bản gốc, đối chiếu điện áp, via, footprint, hành lang đồng, các điều kiện còn cần xác minh. |
| V04 | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | Sửa trên bản sao, sao lưu bản chính trước cập nhật. Release đối chiếu SHA-256 của PCB với bản trong ZIP, ảnh, bảng đo và bản khôi phục. |
| V05 | Vi phạm | Đạt trong phạm vi kiểm | Đã sửa tài liệu đảo tên tụ W5500. Các bảng đo và ảnh đính kèm thuộc cùng SHA-256. Báo cáo của các bước trước được giữ theo phiên bản. |
| V06 | Đạt trong phạm vi kiểm | Đạt trong phạm vi kiểm | Rà lại 87 vị trí đã đánh mã và quét thêm vai pad, ngã rẽ cùng các via của đường tín hiệu mới. Ghi số đo và tọa độ ở bảng chi tiết. |

[Đường hồi của 22 net](verification/rule37/tin-hieu-dong-hoi.json) · [Đồng GND cùng lớp và via hồi](verification/rule37/coplanar.json) · [Chuyển lớp SPI](verification/rule37/spi-duong-hoi.json) · [Khoảng cách tới đồng bao via](verification/rule37/spi-khoang-ho-via.json) · [Ba via hồi IO38](verification/rule37/io38-duong-hoi.json)

[DRC KiCad](verification/rule37/drc.json) · [ERC KiCad](verification/rule37/erc.json) · [Đường hồi theo tọa độ](verification/rule37/tham-chieu-GND.csv) · [Hành lang nguồn](verification/rule37/power-corridors.json) · [Via chịu tải](verification/rule37/via-cong-suat.csv) · [Hướng dẫn layout USB của Espressif](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html#usb)
