BẢN SCHEMATIC KẾT NỐI ZK-7180M — 2026-12-08

Mở schematic.kicad_pro trong thư mục này bằng KiCad 10.
schematic-preview.pdf là toàn bộ sơ đồ; RFID-preview.png là khối RFID đã sửa.

P1 đã đổi từ HY2.0 4 chân sang symbol đầu nối host 12 chân của ZK-7180M:
- 1, 2: VCC, nối net +5 hiện có. Dùng cả hai dây/chân cấp nguồn.
- 3, 4: GND. Dùng cả hai dây/chân hồi dòng.
- 5: EN, kéo lên +5 qua R99 = 10k, 0805. Module luôn được enable khi có nguồn.
- 6, 7, 8, 11, 12: Reserved; đánh dấu no-connect, không nối GND hoặc nguồn.
- 9: RXD của module, nhận TX từ ESP32-S3 GPIO1 (M1 chân39), qua R15 = 33Ω.
- 10: TXD của module, đưa về RX tại ESP32-S3 GPIO2 (M1 chân38), qua R16 = 33Ω.
UART dùng mức logic 3.3V. Không đi qua MAX3232/khối RS232 điện áp lưỡng cực.
Firmware cần chọn GPIO1=UART TX, GPIO2=UART RX; baud và protocol theo user manual của đúng module.
EN không nối trực tiếp đến GPIO ESP32 vì hãng cho phép pull-up EN lên VCC 5V.

Nguồn và cơ khí còn cần chốt
Hãng nêu VCC 3.8–5.25V, danh định5V, dòng điển hình1.5A và tối đa2.5A.
Nguồn +5 hiện có dùng chung TPS5430 (3A theo TI), qua D10 SS34. Chưa có ngân sách tải toàn mạch,
thông số dòng bão hòa L1, layout và dữ liệu nhiệt để kết luận đủ2.5A cho RFID đồng thời các khối khác.
Điểm trước D10 được ghi khoảng5.4V; cần kiểm tra điện áp thực tại module trong cả tải nhẹ và tải nặng,
bao gồm dung sai, sụt áp cáp/diode và xung tải. Không lấy tên net +5 làm bằng chứng điện áp đúng.
Giữ C53/C54/C55=22uF và C52=100nF hiện có; khi layout đặt tụ gần đầu cấp nguồn P1.
Chưa tạo/gán footprint P1: tài liệu web không nêu mã đầu nối, bước chân hoặc định mức dòng chân.
Không dùng lại footprint HY2.0 4P. Cần connector/cáp12 chân đúng loại, xác nhận hướng pin1
và đánh số khi nhìn hai đầu cáp; sơ đồ phía dưới module6 pad có cách đánh số khác, không áp dụng cho P1.
Module cần tản nhiệt và anten phù hợp qua MMCX-J theo hãng; đây không phải layout RF/thermal hoàn chỉnh.

Kiểm tra bản sửa
213 linh kiện: thay P1 và thêm R99; toàn bộ kết nối giữa các chân ngoài P1/R99 giữ nguyên.
Netlist KiCad xác nhận từng đường nguồn, GND, EN và UART theo bảng ở trên.
Không phát sinh lỗi ERC mới. Tổng còn 35 lỗi và 1237 cảnh báo tồn tại từ sơ đồ nhập.
Không có lỗi liên kết symbol/footprint trong bản sửa. Điều này không thay thế xác nhận cơ khí P1.
verification/rfid-change-check.json, erc.json và schematic.net.xml là kết quả hiện tại.
verification/import-baseline/ chứa kết quả chuyển đổi lịch sử trước sửa RFID.
component-mapping.csv đã cập nhật P1 và R99:194/213 linh kiện có footprint,19 còn chưa chốt.
Chưa có PCB, chưa kiểm tra DRC, nguồn thực tế hay giao tiếp trên phần cứng.

Nguồn
Pinout, nguồn, UART và ảnh đánh số chân:
https://www.zk-rfid.com/en/product_show.php?id=84&lm=46
TPS5430:
https://www.ti.com/lit/ds/symlink/tps5430.pdf
ESP32-S3-WROOM-1/1U:
https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf
