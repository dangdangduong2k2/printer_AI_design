# Kiểm tra điện và mô phỏng PCB máy in R2

**Kết luận ngày 11/12/2026. Chưa duyệt gia công R2 theo tiêu chí điện.** PCB qua DRC và khớp netlist. Mạng ENA của nguồn 24 V → 5 V chưa bảo đảm khởi động. Ngoài ra, bốn nhóm strobe đầu in nhận cùng một tín hiệu và ba tuyến SPI của W5500 có đoạn thiếu GND ở lớp sát tín hiệu. Cần xử lý nguồn trước khi duyệt bản lắp.

Bản đã kiểm là `printer_AI_design_R2.epro2`, SHA-256 `191f0fa08f70468ebac49cc02286b62efcea05f3a10042ff4249a5bde2b37337`. EasyEDA Pro CLI báo **0 vi phạm DRC, 0 phép kiểm lỗi, 0 đường hở** sau khi đổ lại đồng. Có 810 chân PCB đối chiếu đúng net và 264 linh kiện trong bản kiểm. [Bản kiểm DRC và netlist](../Kiem-tra-truoc-gia-cong-R2.md)

## 1. Nguồn 24 V → 5 V và chân ENA

R82 680 kΩ nối +24 V đến U1.5 và R83 33 kΩ nối U1.5 xuống GND. Cả hai đều có trong danh sách lắp của R2. Theo datasheet TPS5430 Rev. L, trên 1,3 V mới bảo đảm bật. TI yêu cầu tránh mắc trở từ ENA xuống GND. Khi cần tự khởi động, để ENA hở. Khi cần điều khiển ngoài, dùng ngõ ra cực máng hở hoặc cực góp hở. [Texas Instruments, chân 5 và mục 6.3.3](https://www.ti.com/lit/ds/symlink/tps5430.pdf#page=9)

Với điện trở kéo lên nội 1,5 MΩ tới 3,3 V theo sơ đồ khối của TI, ngspice tính được **1,156 V** tại ENA khi VIN = 24 V. Đặt R82 và R83 vào hai đầu dung sai ±1% cho dải **1,135–1,177 V**. Dải này chỉ quét hai trở ngoài. Một mẫu thực có thể bật ở ngưỡng thấp hơn, nhưng cấu hình lắp hiện tại thiếu biên khởi động theo đặc tính bảo đảm.

**Phương án sửa.** Nếu yêu cầu là có 24 V thì nguồn tự bật, chuyển cả R82 và R83 sang DNP để dùng chức năng khởi động nội. Nếu máy cần ngắt ở một ngưỡng sụt áp 24 V cụ thể, phải chọn ngưỡng đóng, ngưỡng ngắt và dùng mạch giám sát ngõ ra cực máng hở. Đây là hai chức năng khác nhau. Sau khi chọn, cập nhật schematic/BOM đồng bộ rồi kiểm khởi động ở điện áp vào thấp nhất cho phép, đặc biệt khi motor và đầu in gây sụt áp.

Đã chạy thêm hai lần khởi động 12 ms bằng macromodel PSpice 2014 của TI trên ngspice 42 tại 27 °C. Nguồn vào tăng từ 0 lên 24 V trong 0,1 ms, tải sau D10 là 12,5 Ω, cuộn cảm 22 µH và tụ lọc chính 440 µF. Các trị số dưới đây là trung bình từ 11 đến 12 ms. Mô hình dùng diode xấp xỉ và ESR giả định.

| Cấu hình mô phỏng | Điện áp trước D10 | Điện áp đường +5 sau D10 |
|---|---:|---:|
| Lắp R82/R83 như R2 | 5.381 V | 5.010 V |
| Thử tự khởi động, DNP cả R82/R83 | 5.381 V | 5.010 V |

Macromodel năm 2014 dùng nguồn kéo ENA 5 µA. Ở trường hợp thả nổi ENA, macromodel cũ cho giá trị nội 24,05 V ngay tại nút ENA, cho thấy giá trị DC của chân này trong mô hình cũ không đại diện cho chân vật lý. Hai lần chạy đều cho +5 khoảng 5,01 V tại tải thử. Datasheet Rev. L năm 2026 đổi phần mô tả sang điện trở kéo lên nội 1,5 MΩ và làm rõ yêu cầu đối với chân ENA. Điều kiện quyết định cho phần cứng R2 là ngưỡng bảo đảm theo datasheet hiện hành. Hai lần chạy này dùng một tải và một nhiệt độ, chưa xác nhận khởi động và ổn định vòng điều khiển ở mọi góc linh kiện/tải. [Macromodel của Texas Instruments](https://www.ti.com/lit/zip/SLVMCU8) · [Lịch sử sửa đổi datasheet](https://www.ti.com/lit/ds/symlink/tps5430.pdf#page=26)

Về layout nguồn, khoảng hở mép pad U1.7–C10.2 khoảng 0,98 mm và U1.6–C10.1 khoảng 1,08 mm. Với C9 4,7 µF, khoảng hở U1.7–C9.2 khoảng 3,56 mm. Đây là khoảng cách thẳng tối thiểu giữa pad. Khi chỉnh khối nguồn, ưu tiên rút ngắn cả nhánh VIN và nhánh GND của tụ gốm. TI chỉ dẫn đặt tụ bypass trong phạm vi 1 mm từ mỗi chân VIN và GND. [TPS5430, bảng mô tả chân](https://www.ti.com/lit/ds/symlink/tps5430.pdf#page=3)

## 2. Motor tối đa 2 A

Với TB6600HG ở TQ mức cao, dòng đỉnh điều chỉnh mỗi pha theo VREF/(3 × RNF). R11/R12 = 0,47 Ω, R8 = 27 kΩ, R9 = 4,7 kΩ, RV7 = 10 kΩ, R6 = 1 MΩ, nguồn đặt dòng = 3,3 V. Mô phỏng mạch đặt dòng cho kết quả danh định dưới đây. [Toshiba TB6600HG](https://toshiba.semicon-storage.com/info/TB6600HG_datasheet_en_20160610.pdf?did=14683&prodName=TB6600HG#page=7)

| Vị trí RV7 | VREF | Dòng đỉnh đặt mỗi pha |
|---|---:|---:|
| Thấp nhất | 0,370 V | 0,263 A |
| Giữa hành trình điện | 0,762 V | 0,540 A |
| Cao nhất | 1,152 V | 0,817 A |

Nếu **2 A là giới hạn mỗi pha**, dòng đặt lớn nhất của R2 nằm dưới giới hạn. Nếu cần chạy gần **2 A/pha** để đủ lực kéo, RV7 hiện hữu không đủ dải. Với shunt đang dùng, 2 A cần VREF = 2,82 V, vượt dải khuyến nghị của Toshiba. Mỗi shunt 0,47 Ω tiêu tán 1,88 W nếu duy trì liên tục 2 A, trong khi BOM dùng loại 1 W. Chưa có điện trở, điện cảm cuộn dây, đặc tuyến mô-men và thông tin tản nhiệt để kết luận về dòng thực theo tốc độ, lực kéo hoặc nhiệt độ driver. Dòng pha motor và dòng motor lấy từ nguồn 24 V là hai đại lượng riêng.

## 3. Điện áp VH tại đầu nối H1 trong xung in 1.000 µs

Cả bốn nhánh STB1–STB4 dùng chung U8.14 qua R4, R44, R49 và R52. Khi dữ liệu in yêu cầu nhiều chấm đen, nhiều nhóm có thể được kích cùng lúc. Mã đầu in, điện trở mỗi chấm, số chấm đồng thời và điện áp VH cho phép sẽ quyết định điều kiện đạt của đầu in thực.

Mô hình dùng nguồn 24 V giới hạn khoảng 2 A theo E10, Q1 đã mở với điện trở 0,115 Ω, SW1 giả định 20 mΩ, đường cấp ngoài có điện cảm 1 µH, ESR gộp 40 mΩ và điện trở đồng trích từ PCB. Xung tải dòng tại H1 có sườn 2 µs, đoạn đỉnh bằng 1.000 µs. Dòng nền mặc định 0,35 A là giả định cho các tải còn lại trên bus. Hai trường hợp so sánh là điện trở vòng ngoài 0,10 Ω với 690 µF và 0,30 Ω với 552 µF. Mô hình kết thúc tại H1, trước cáp đầu in. [Điều kiện điện trở dẫn Q1, Alpha & Omega Semiconductor](https://www.aosmd.com/products/mosfets/p-channel-mosfets-8v-60v/aod407)

| Dòng xung đầu in giả định | VH thấp nhất, 0,10 Ω / 690 µF | VH thấp nhất, 0,30 Ω / 552 µF |
|---|---:|---:|
| 0,50 A | 23,82 V | 23,65 V |
| 1,00 A | 23,69 V | 23,42 V |
| 1,65 A | 23,52 V | 23,12 V |
| 2,00 A | 23,04 V | 22,64 V |
| 4,00 A | — | 18,88 V |

![Điện áp tại H1 và dòng lấy từ nguồn khi tải xung giả định là 2 A](Dang-song-H1.png)

**Trường hợp in liên tục.** Với cấu hình 0,30 Ω / 552 µF và xung tải đầu in giả định 2 A, tăng tải nền để khảo sát lúc motor và điện tử cùng hoạt động cho kết quả sau. Dòng nền 1 A đại diện tải DC khác của toàn bo và cần đo ở đầu vào. Mô hình dùng tải dòng không đổi trong xung và giới hạn dòng nguồn kiểu tĩnh. Đầu in điện trở thực và nguồn có chế độ ngắt rồi thử lại có thể cho dạng sóng khác.

| Tải nền | Chu kỳ bao gồm 1 ms in | Số xung | VH thấp nhất xung đầu | VH thấp nhất xung cuối |
|---|---:|---:|---:|---:|
| 0,35 A | 2 ms | 25 | 22,64 V | 22,64 V |
| 0,35 A | 5 ms | 10 | 22,64 V | 22,64 V |
| 1,00 A | 2 ms | 25 | 21,46 V | 21,16 V |
| 1,00 A | 5 ms | 10 | 21,46 V | 21,46 V |

Để xác nhận điều kiện đạt, cần mã đầu in hoặc dòng VH thực khi in hàng đen nhất, chu kỳ strobe ngắn nhất và dải VH cho phép. Trên bo mẫu, đo VH so với GND tại H1 và tại đầu in với cáp thực, đồng thời ghi dòng vào 24 V lúc motor kéo tải. Thời gian xung đơn lẻ chưa xác định năng lượng chấm in hay nhiệt độ khi in liên tục.

## 4. Điện trở đường đồng và đường hồi tín hiệu

Trích hình học bốn lớp từ archive đã kiểm SHA, gồm đường dây, vùng đổ đã lấp, nhánh nối nhiệt của pad và via. Giải DC ở khoảng 20 °C với đồng lớp ngoài 35 µm, lớp trong 15,2 µm, giả định mạ thành lỗ 25 µm. Mỗi net chạy hai cỡ lưới, nhỏ nhất 0,10 mm cho các nhánh cấp và 0,25 mm cho GND. Mô hình chia đều dòng giữa các chân VH và giữa các chân GND ở H1. Điện trở tiếp xúc, tự nung nóng và chênh lệch chia dòng trong cáp chưa được xác nhận.

| Đường đồng | Điện trở gần đúng |
|---|---:|
| Jack 24 V đến đầu vào SW1 | 7,35 mΩ |
| Sau SW1 đến source Q1 | 11,37 mΩ |
| Drain/tab Q1 đến H1.1–8 | 11,00 mΩ |
| GND H1 về jack | 1,96 mΩ |
| Tổng đồng vòng cấp đầu in | **31,69 mΩ**, sụt khoảng **63 mV tại 2 A** |
| Sau SW1 đến chân VIN của U1 | 6,72 mΩ |
| Sau F1 đến hai chân cấp nguồn motor của U3 | 11,09 mΩ |
| Vòng hai đường pha A, từ U3 đến P2 và về U3 | 40,10 mΩ |
| Vòng hai đường pha B, từ U3 đến P2 và về U3 | 96,17 mΩ |

Tại dòng đỉnh đặt hiện hữu 0,817 A, hai đường đồng pha B tiêu tán tổng khoảng 64 mW tại thời điểm đạt đỉnh. Nếu đổi thiết kế lên 2 A/pha, con số tức thời tương ứng là 385 mW. Nhiệt độ thực còn phụ thuộc chu kỳ dòng, môi trường, vỏ và tản nhiệt.

Với W5500, ba đoạn B.Cu đi qua vùng thiếu GND trực tiếp trên In2.Cu. Bên dưới vẫn có GND ở In1.Cu. Quy tắc E03 cho phép dùng lớp tham chiếu sâu hơn, nhưng vòng hồi dòng lớn hơn tại các đoạn chuyển vùng. Tọa độ dưới đây tính từ góc trên trái PCB, X sang phải và Y xuống.

| Tín hiệu | Đoạn liên tục dài nhất thiếu GND sát bên | Tọa độ giữa đoạn (mm) |
|---|---:|---|
| W5500_MOSI | 16,63 mm | (50,81 / 47,00) |
| W5500_MISO | 13,75 mm | (49,63 / 46,50) |
| W5500_CLK | 5,43 mm | (50,06 / 36,44) |

Ưu tiên cho SCLK nền GND liên tục, rồi xử lý MOSI/MISO. Có thể đi trên F.Cu phía trên In1 hoặc bố trí GND In2 liên tục và via GND gần chỗ đổi lớp. Đánh giá lại sau khi đổ đồng. Để duyệt ở tần số SPI thực, cần thời gian sườn, tải và dạng sóng tại chân nhận. Phép chiếu hình học này đã loại vùng hở tại chân/via xuyên cùng net và vùng cách ly cố ý của MagJack.

## 5. Ethernet và USB

Bộ giải trường điện tĩnh 2D dùng tiết diện đường F.Cu theo stackup R2, đồng dày 35 µm, điện môi đến mặt phẳng tham chiếu 0,2104 mm, Dk = 4,4 và solder mask Dk = 3,8. Kết quả vi sai lấy từ nghiệm kích đối pha trên lưới lần lượt 10, 5 và 2,5 µm. Mô hình giả định đoạn đường thẳng đồng nhất, lớp GND liên tục và bỏ qua đồng cùng lớp ở lân cận. [Stackup JLCPCB](https://jlcpcb.com/impedance)

| Cặp | Rộng / khe | Mục tiêu | Kết quả trên lưới mịn nhất | Chênh so với bước lưới trước |
|---|---|---:|---:|---:|
| Ethernet MDI | 0,215 / 0,200 mm | 100 Ω | 102,48 Ω | 1,08 Ω |
| USB | 0,290 / 0,210 mm | 90 Ω | 91,64 Ω | 0,96 Ω |

Hai tiết diện danh định gần mục tiêu. Hai đường CH340_D+/D− có nền GND liên tục theo phép chiếu sau khi loại vùng lỗ. Ở các tuyến TX/RX Ethernet, phần dư dài nhất bên ngoài vùng cách ly chủ đích là khoảng 0,004 mm, sát biên đa giác. Khi đặt hàng, chốt stackup và trở kháng kiểm soát với xưởng. Kết quả tiết diện chưa xác nhận sai số công nghệ, đầu nối, eye diagram hoặc EMI toàn hệ thống.

[Dữ liệu mô phỏng, netlist SPICE, CSV dạng sóng và kết quả giải trường](Du-lieu-mo-phong-R2.zip)
