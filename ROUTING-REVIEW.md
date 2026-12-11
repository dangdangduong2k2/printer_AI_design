# Rà soát đường đồng PCB máy in

[Kết quả sửa và rà lại 37 rule](RULE37-REPAIR.md) · [Ảnh cả bốn lớp](previews/board-4-layers.png)

Các mốc bên dưới ghi lại từng lần đi dây trước bản này.

Sau lần rà soát dưới đây, cặp USB đã được đi lại tại PUSB1. [PCB hiện hành và ảnh đối chiếu USB‑B](USB-B-REVIEW.md)

Đã rà 104 net có dây, via hoặc vùng đồng trên F.Cu, In1.Cu, In2.Cu và B.Cu. So với bản trước, hình học dây, via hoặc phần đồng vát đã thay đổi trên 31 net. Tổng số đoạn dây chuyển từ 1366 xuống 1326. Cả 451 via được giữ lại. [Hình trước và sau](previews/routing-wide-review.png) · [Bốn lớp toàn bo](previews/board-4-layers.png) · [Bảng đối chiếu từng net](verification/routing-wide-nets.csv)

## Những vị trí đã xử lý

- Ở mạch motor, dời điểm rẽ MOTOR_TQ khỏi via, đưa MOTOR_RESET vào R122 theo trục pad và xử lý các góc lõm tại VREF, R118 và tín hiệu MO. Bốn dây pha motor vẫn giữ bề rộng 1,04 mm và đi trên cùng lớp từ đầu tới cuối.
- Ở mạch nạp và Ethernet, nắn EN, IO0 và W5500_CS, xử lý các điểm rẽ hoặc vai tại DTR, IRQ và chân mass vỏ cổng Ethernet. Cặp USB và cặp Ethernet từ PHY đến biến áp đã được đối chiếu lại. Đã thử nắn W5500_MOSI trên B.Cu. Phương án thử làm đoạn thiếu GND tham chiếu dài nhất tăng từ 3,94 lên 7,23 mm nên PCB giữ đường cũ tại đó.
- Ở đầu in, rút ngắn DI2 và gộp các đoạn chuyển hướng thừa trên DO2, STB1, STB2. Các điểm tâm đường gặp nhau 90° bên trong pad hàn đã được đối chiếu với biên đồng bên ngoài pad.
- Ở nguồn, chỉnh đường bootstrap U1, các lối vào pad 3,3 V và chỗ nối vùng đồng nguồn analog. Điều chỉnh vị trí một số via tại C26 và C50. Mỗi cụm vẫn có 12 via VMOTOR. Khoảng hở nhỏ nhất giữa hai vành via cùng cụm đạt ít nhất 0,16 mm trên lớp đi qua. Các via vẫn tiếp xúc đồng ở cả F.Cu và In2.Cu. Đã xác nhận nguồn đi qua pad tụ trước khi tới U3. [Kiểm tra thứ tự cấp nguồn](verification/motor-current.json)

## Kết quả kiểm tra

Đã đổ lại đồng trước khi so sánh nhóm pad và chạy KiCad DRC. Các nhóm chân nối điện và vị trí linh kiện đều khớp bản trước. Toàn bo còn 34 lỗi DRC, 2 cảnh báo, 4 mục đối chiếu schematic–PCB và 217 kết nối chưa đi. [DRC của bản này](verification/motor-drc.json)

Phép quét biên đồng đánh dấu 167 điểm trước khi sửa và 73 điểm sau khi sửa. Trong bản sau có 58 điểm tại các chấu nối nhiệt của pad xuyên lỗ, 7 điểm nằm trong vùng đồng liên tục tại đường ghép hai polygon cùng net và 8 điểm trên biên cong hoặc góc tù. Hai góc nhọn trên vùng GND lớp In2.Cu tại (41,569 mm, 44,400 mm) và (54,692 mm, 32,703 mm) đã được vát. Phép quét ban đầu lấy mẫu cách đỉnh 0,045 và 0,115 mm. Các điểm còn lại được đối chiếu trên biên hợp nhất sau khi đổ đồng ở khoảng lấy mẫu 0,10, 0,20 và 0,35 mm. Chi tiết nhỏ hơn khoảng lấy mẫu có thể không xuất hiện trong danh sách. [Danh sách tọa độ](verification/routing-wide-corners.csv) · [Số đo tại từng điểm](verification/routing-wide-corner-details.json)

Quy tắc E08e đã được lưu trong [quy tắc chính của project](PCB_RULES.md). Khi đủ khoảng hở, đi theo trục pad hoặc đổi hướng một lần 45° rồi vào pad. Nếu hai nhánh gặp nhau ở via tạo khe nhọn, dời điểm rẽ khỏi via và vát các vai tại điểm rẽ.
