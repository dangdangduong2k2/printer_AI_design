# Khối motor TB6600HG — cập nhật 08/12/2026

[Bản PCB MOTOR-01, ảnh bốn lớp và kết quả kiểm tra](MOTOR-ROUTING.md)

Đã thay U3 DRV8825PWPR bằng **Toshiba TB6600HG, LCSC C66042**, trong project chính `schematic.kicad_pro`. Mở khối **MOTOR TB6600HG** trên trang chính để xem trang chi tiết. Các linh kiện quanh IC nối bằng dây trực tiếp; nhãn chỉ chú thích dây và liên kết với trang chính. RFID và mạch cảm biến giữ nguyên.

## Motor và đầu cắm

Ảnh đọc được `RB STEP MOTOR 42PMGD20038-10WD-…`; phần cuối chưa rõ, không có dòng định mức mỗi pha. Không dùng thông số của motor cùng họ để gán cho motor này. Thiết kế tiếp tục dùng nguồn **24 V từ bản cũ**; chưa có thử nghiệm phần cứng.

| P2 | Cuộn dây | TB6600HG |
|---|---|---|
| 1 | B2 | OUT1B, chân 12 |
| 2 | B1 | OUT2B, chân 10 |
| 3 | A2 | OUT2A, chân 14 |
| 4 | A1 | OUT1A, chân 16 |

Thứ tự trên giữ nguyên kết nối bản cũ, kể cả tên B1/B2 vốn khác thứ tự OUT1B/OUT2B. Đo thông mạch khi tắt nguồn để xác nhận hai cặp dây cuộn motor; không suy đoán theo màu dây. Trên PCB MOTOR-01, P2 dùng footprint HY-4A đứng xuyên lỗ, bước 2,00 mm.

## Đặt dòng và thay biến trở bằng trở dán

- R11/R12: **0,47 Ω, 1%, ít cảm kháng, 2512, ít nhất 1 W**, thay 0,2 Ω/0805 cũ.
- RV7: Bourns 3386P-1-103LF, 10 kΩ; R8=27 kΩ và R9=4,7 kΩ giới hạn hai đầu dải chỉnh.
- R6=1 MΩ kéo wiper về thấp khi hở; không coi VREF ngoài dải quy định là bảo đảm tắt driver. Tắt bằng ENABLE.
- TP1 đo VREF, TP4 đo GND. C24 lọc VREF.
- **R118/R119 mặc định DNP**, có footprint 0805. R118 thay đoạn RV7 chân 1–2; R119 thay đoạn 2–3. Sau tune, tháo RV7, đo ngoài mạch và chọn hai trở gần giá trị đã đo; giữ R8/R9. Đo lại VREF sau thay.

Với TQ=1, `I100% = VREF / (3 × 0,47) = VREF / 1,41` A. Đây là mức dòng đỉnh điều khiển, không tự động tương đương dòng RMS motor. Tính cả tải R6, dải chỉnh danh định khoảng **VREF 0,370–1,152 V**, tương ứng **0,263–0,817 A**. Sai số biến trở, nguồn, điện trở, bias VREF và driver làm thay đổi kết quả. Đây là **dải chỉnh**, chưa phải dòng định mức đã xác nhận của motor.

Đặt RV7 về phía chân 3/minimum, giữ ENABLE=0, đo VREF trước khi chạy. Chưa tăng dòng đến đầu trên của dải nếu chưa xác nhận định mức motor. Công suất shunt tại đầu trên danh định khoảng 0,314 W mỗi con; chọn ≥1 W có dự phòng. Kiểm tra nhiệt IC/motor và tản nhiệt khi chạy tải thực.

## Điều khiển và firmware hiện tại

Đã gom hai IC mở rộng thành **một U9 TCA9535PWR, I²C7-bit0x26**,16 I/O (11 dùng,5 dự phòng). Không còn U18/TCA9534 hoặc PCF8574. Bảng chân và trình tự khởi tạo đầy đủ ở [IO-SINGLE-TCA9535.md](IO-SINGLE-TCA9535.md).

STEP giữ **GPIO39 / M1.32 → U3.21**, DIR giữ **GPIO40 / M1.33 → U3.22**. TCA9535 chỉ điều khiển mode, ENABLE, RESET, TQ và các tín hiệu phụ khác.

| Port U9 | Tín hiệu |
|---|---|
| P00/P01/P02 | M2/M1/M0 → TB M3/M2/M1 |
| P10, chân13 | ENABLE → U3.18 |
| P11, chân14 | RESET → U3.19 |
| P12, chân15 | TQ → U3.3 |

Khởi tạo an toàn: giữ STEP=0, ghi Output1(03h)=00h, Output0(02h)=1Fh, Polarity04h/05h=00h, rồi Config0(06h)=C0h và Config1(07h)=F8h. P06/P07 là input CL/KEY. Chỉ bật sau khi mọi thao tác I²C thành công, nguồn ổn định và VREF đã được kiểm tra.

Chọn microstep bằng ba bit thấp **Output0(02h)**, giữ nguyên bit đèn/buzzer:0/7=standby;1=full;2=half-A;3=half-B;4=1/4;5=1/8;6=1/16. Dừng STEP và reset pha trước khi đổi mode.

Motor dùng **Output1(03h)**: chờ ít nhất5 ms cho nguồn/VREF/thoát standby; ghi05h (EN=1,RESET=0,TQ=1), chờ1 ms, ghi07h rồi phát STEP. TQ=1 chỉ dùng sau khi xác nhận dòng motor; TQ=0 cho30% bằng01h rồi03h. Xung STEP HIGH/LOW đều ít nhất3 µs.

Giữ ENABLE=0 trước cấp/ngắt24 V. Nếu ESP32 reset nhưng U9 còn nguồn, U9 có thể giữ lệnh trước; firmware phải disable ngay khi khởi tạo. Không tự chạy lại sau mất nguồn motor.

## Nguồn, trạng thái và footprint

F1 dùng ứng viên Littelfuse 0451001.MRL (1 A/125 V, very fast), bảo vệ riêng nhánh motor; phải kiểm tra phối hợp dòng khởi động/inrush trên prototype. C25 Panasonic EEUFR1H101 100 µF/50 V, D8×11,5 mm, pitch3,5 mm; C26/C50 100 nF/50 V đặt sát hai chân VCC.

C51=100 nF tại VREG. R5/R7=33 kΩ kéo ALERT/MO lên **VREG của driver**, không lên nguồn ESP32. TP2/TP3 thuộc miền 5 V, chỉ để đo; không nối trực tiếp ESP32. Latch/Auto nối GND.

Footprint U3 riêng `project_motor:HZIP25-P-1.00F_Vertical` dựa trên bản vẽ Toshiba: 25 chân, bước chiếu 1 mm, hai hàng cách 4 mm, bước mỗi hàng 2 mm. Chân lẻ ở hàng trước, chân chẵn sát thân; pin1 có pad vuông. Lỗ khoan chọn 1,1 mm/pad1,8 mm là lựa chọn land pattern, cần kiểm tra khớp linh kiện thực trước chế tạo. Các lỗ bắt tản nhiệt nằm trên mặt đứng của vỏ, không biến thành lỗ khoan PCB. Courtyard chưa bao gồm tản nhiệt ngoài; cần chừa không gian khi layout.

## Kết quả kiểm tra hiện tại

142/142 chân của hai khối motor và I/O khớp netlist KiCad. Có một U9 TCA9535PWR; motor26 linh kiện, I/O23 linh kiện. Ba trang motor/I/O/optical đều0 lỗi và0 cảnh báo ERC. Toàn project còn33 lỗi và967 cảnh báo kế thừa; đây là kết quả ở mốc chuyển schematic, trước khi đi dây PCB. Báo cáo hiện tại ở `verification/io-verification.json`.

Dòng định mức motor, tản nhiệt và phối hợp cầu chì cần đối chiếu với cụm máy thực. Chi tiết I/O/firmware: [IO-SINGLE-TCA9535.md](IO-SINGLE-TCA9535.md).

Nguồn: [Toshiba TB6600HG](https://toshiba.semicon-storage.com/info/TB6600HG_datasheet_en_20160610.pdf?did=14683&prodName=TB6600HG), [TI TCA9535](https://www.ti.com/lit/ds/symlink/tca9535.pdf).
