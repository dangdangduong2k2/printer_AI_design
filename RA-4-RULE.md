# Rà E05, E05a, E08e và E13 trên bo máy in

Ngày 11/12/2026. PCB `5a3c3224321f1bf6e69c495bffa2cb1a286af222a8e15f3cd6d60c326950789f`, bản trước `b7985701d4d6`. Cả bốn mục đạt trong phạm vi thiết kế trên file. [Bảng cần xác minh](CAN-XAC-MINH.md) · [Ảnh toàn bo bốn lớp](previews/board-4-layers.png).

## E05 · Đường cấp và đường hồi của tụ

Đã đối chiếu 69 tụ với chức năng trên schematic. Có 34 tụ phục vụ tải hoặc bộ lọc cục bộ, 15 tụ phân phối nguồn và 20 tụ phục vụ chức năng khác. Đã lần riêng đường cấp và đường về chân GND của tải cho cả 34 tụ. Có 63/63 pad GND của tụ nối về cụm GND chung. Bảng đo ghi bán kính hành lang tìm được đường đồng theo từng hướng. [34 tụ và chân thực](verification/four-rule/boucles-condensateurs.csv) · [Phân loại đủ 69 tụ](verification/four-rule/capacitor-inventory.json) · [Tụ trên nguồn phân phối](verification/four-rule/distribution.json).

- **Đầu in H1.** Dời C63 đến (95,95; 112,00) mm và C64 đến (92,05; 112,00) mm, trên mặt linh kiện. Nhánh 5 V cục bộ rộng 0,80 mm trên B.Cu nối H1.17 tới cụm tụ. Đường hồi của C63 đã lần tới H1.23, của C64 tới H1.15. Di chuyển chữ H1 để nhường vị trí hai tụ.
- **TB6600.** C26 hồi về U3.13 (PGNDB), C50 về U3.17 (PGNDA). Tại bốn chân U3.8/.10/.16/.18, đã bỏ vành pad ở lớp trong nơi chân không kết nối, giữ lỗ mạ, pad ngoài và pad lớp trong có kết nối. Đã cập nhật cùng thiết lập trong footprint dự án. Bán kính tìm thấy đường hồi cục bộ giảm từ 6 và 7 mm xuống 1,5 mm ở cả hai nhánh. Đã loại một polygon GND thừa vốn không có đồng sau đổ ở bản trước.
- **CH340X.** Hồ sơ trước đã gán ngược hai tụ. Phép cắt đồng trên bản hiện hành xác nhận C56.2 cấp U4.7 (VCC) và C57.2 cấp U4.10 (V3). [Kiểm đường qua vùng pad](verification/four-rule/board-feedcuts.json).

## E05a · Cụm via → pad nguồn của tụ → chân IC

Đã sửa polygon +24 V theo đường **10 via → C10.2 → U1.7/VIN**. C9 cùng cụm nguồn, song song với C10. Cả 10 vành via tiếp xúc 100% với đồng cùng net ở mặt trên và mặt dưới. Hai tiết diện đo được 1,2075 và 1,2901 mm. Khi loại phần đồng tại pad C10.2 trên bản phân tích, cả 10 via đều mất đường đến U1.7. Hai nhánh motor giữ nguyên thứ tự F1 → cụm 12 via → C26.1 → U3.6 và F1 → cụm 12 via → C50.1 → U3.20. Hai tụ ESP32 giữ thứ tự C13 rồi C14 trên đường vào M1.2. [Số đo tại U1](verification/four-rule/board-vin.json) · [Hai nhánh motor](verification/four-rule/feed.json).

Tổng cộng 19 phép cắt qua vùng pad cho kết quả ngắt kết nối nguồn–tải trên bốn lớp khi tính cả vai đồng 0,05 mm. File số đo ghi riêng kết quả khi chỉ dùng biên pad và khi tính thêm vai đồng. [19 phép cắt](verification/four-rule/board-feedcuts.json).

## E08e · Giảm góc bẻ và đổi lớp

Đã chỉnh tám đoạn trên sáu net. Năm đoạn thuộc MOTOR_EN, W5500_RST và IO6 bỏ tổng cộng 10 góc bẻ. Ba đoạn thuộc A0, A2 của U9 và IO7 được gộp các đoạn thẳng đồng trục. Không thêm via tín hiệu. Quét 870 chuỗi đồng cùng lớp, gồm 86 chuỗi nhạy cảm được bảo vệ. Lượt mở rộng xét 2.064 đoạn dài hơn đường trực tiếp 45°. Đã xét 83 cặp via đi và về, thử 124 vị trí dịch dây cản. Không tìm thấy thêm phương án rút gọn hợp lệ trong tập đã thử. Mỗi tuyến chức năng và nhánh phụ được kiểm đều trong giới hạn 5 via. [Tọa độ trước/sau](verification/four-rule/detours.json) · [Quét mở rộng](verification/four-rule/extended-post.json) · [Cặp via](verification/four-rule/pairs-via.json) · [Dịch dây cản](verification/four-rule/paired-reroutes.json).

## E13 · Cách ly Ethernet J4

Đối chiếu biên đồng trong vùng cách ly trên từng lớp cho kết quả trùng bản đã duyệt. Diện tích plane nguồn hoặc GND lấn trong vùng cấm là 0 mm² ở F.Cu, In1.Cu, In2.Cu và B.Cu. Khoảng hở GND hệ thống–ETH_CHASSIS nhỏ nhất 2,0405 mm. Các chân vỏ J4 nối ETH_CHASSIS, ghép về GND qua C73. Đã lần đường hồi của 6/6 net phía PHY tới biên J4, nguồn analog sau L4 đến tụ và chân tải, cùng XI/XO của W5500 (đều 0 via). [Hình học theo lớp và pinout](verification/four-rule/board-j4.json) · [Nguồn và mass analog W5500](verification/four-rule/board-analog.json) · [Hướng dẫn phần cứng WIZnet](https://docs.wiznet.io/Design-Guide/hardware_design_guide).

## Kiểm lại bản bàn giao

KiCad 10.0.6 báo 0 vi phạm DRC, 0 kết nối hở, 0 lệch schematic–PCB và 0 ERC trên bốn sheet theo cấu hình dự án. Cả sáu hành lang nguồn còn liên tục. Đã kiểm 1382 lối vào pad/via ở hai thang đo góc. E03 xác nhận 125 net toàn tuyến và sáu net tới biên J4, còn 0 net mở phía hệ thống. [DRC](verification/four-rule/board-drc.json) · [ERC](verification/four-rule/erc.json) · [Nguồn](verification/four-rule/rails.json) · [Đường hồi](verification/four-rule/board-e03.json).

KiCad phát cảnh báo bộ đổ đồng đạt giới hạn 8 vòng lặp. Đã mở bản sao của PCB đã lưu, đổ đồng lại và so sánh. SHA-256 của hai file giống nhau, diện tích đồng khác biệt là 0 mm² và DRC lần sau vẫn sạch. [Đối chiếu hai lần đổ](verification/four-rule/stability.json).
