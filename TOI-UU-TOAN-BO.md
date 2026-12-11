# Rà soát đường mạch bo máy in

**Đính chính kết quả E08e của phiên bản này.** Phép đếm via đạt giới hạn. Khi kiểm số góc, đã phát hiện ba nhánh cảm biến đi vòng dù có thể nối thẳng. Xem [Bản sửa RB_SET, G1_SET và G2_SET](CAM-BIEN-SET.md) cùng kết quả rà các vị trí tương tự.

Bản PCB ngày 09/12/2026, mã SHA-256 `d9e67cb2939c9e0dfa2257b710ecffb029e551fc5edef436eb04489b9847ff0b`. Kích thước bo 120 × 115 mm. Ảnh nhìn từ mặt linh kiện, cùng tỉ lệ và gốc tọa độ.

![Bốn lớp đồng của PCB](previews/board-4-layers-d9e67cb2939c.png)

## Đường tín hiệu

Đã đo 105 tuyến chức năng chính và 120 nhánh phụ. Trước khi sửa có 18 tuyến chính và 12 nhánh phụ vượt 5 via. Sau khi sửa còn 0 tuyến chính và 0 nhánh phụ vượt giới hạn.

| Tuyến từng vượt 5 via | Chân đầu → chân cuối | Via trước | Via sau |
|---|---|---:|---:|
| DIR | M1.33 → U3.22 | 13 | 5 |
| PULSE | M1.32 → U3.21 | 10 | 4 |
| MOTOR.EN | U9.13 → U3.18 | 6 | 4 |
| ETH.IRQ | U12.36 → M1.23 | 6 | 2 |
| ETH.RESET | M1.24 → U12.37 | 6 | 2 |
| PRINT.DI2.IN | M1.35 → U8.3 | 6 | 4 |
| PRINT.CLK.IN | M1.6 → U8.4 | 8 | 5 |
| PRINT.LAT.IN | M1.7 → U8.5 | 10 | 4 |
| PRINT.STB.IN | M1.12 → U8.6 | 11 | 5 |
| PRINT.HEAT.EN | M1.31 → Q5.1 | 6 | 5 |
| PANEL.GREEN.DRIVE | U9.7 → Q2.1 | 7 | 5 |
| PANEL.BUZZ.DRIVE | U9.9 → Q3.1 | 8 | 4 |
| PANEL.KEY | P3.2 → U9.11 | 7 | 5 |
| PANEL.COVER | P4.2 → U9.10 | 7 | 5 |
| BOOT.AUTO | U4.6 → M1.27 | 7 | 3 |
| RESET.AUTO | U4.4 → M1.3 | 6 | 4 |
| I2C.SDA | M1.25 → U9.23 | 6 | 5 |
| SPARE4 | R127.2 → U9.17 | 6 | 2 |

Via trong bảng là số lần tín hiệu đổi lớp từ đầu phát đến chân nhận, tính qua các linh kiện nối tiếp. Tổng số via vật lý của một net có thể lớn hơn vì net còn có các nhánh. [Kết quả từng tuyến và nhánh](verification/whole-opt-tuyen.csv) · [Số via và chiều dài theo từng net](verification/whole-opt-net.csv).

## Kết nối và đường hồi

DRC KiCad có 0 lỗi/cảnh báo, 0 kết nối hở và 0 sai khác giữa PCB với schematic. Hành lang cấp nguồn đạt 6/6 theo bề rộng đồng đã duyệt. Có 75/131 net đạt phép kiểm hình học toàn đường hồi GND, 56 net cần xác minh tiếp. [DRC](verification/whole-opt-drc.json) · [Hành lang nguồn](verification/whole-opt-nguon.json) · [Các đoạn hồi cần đối chiếu](verification/whole-opt-gnd.json).

## 37 quy tắc thiết kế

26 đạt, 11 cần xác minh và 0 vi phạm. Các phép kiểm hình học của PCB và những hạng mục cần đo trên mẫu được ghi riêng trong bảng. [Xem toàn bộ 37 quy tắc](verification/whole-opt-37-d9e67cb2939c.csv).


KiCad đã đổ đồng lại hai lần trên bản sao. Cả hai lần đều hội tụ, không có cảnh báo và giữ nguyên hình đồng trên bốn lớp. [Đối chiếu các vùng đồng](verification/whole-opt-evidence/pour-refill.json).

Phép DRC mở rộng báo 1 cảnh báo ngoài cấu hình DRC chính. [Chi tiết từng cảnh báo](verification/whole-opt-drc-mo-rong.json).

## Thay đổi trên cả bốn lớp

| Phép đo | Trước | Sau |
|---|---:|---:|
| Tổng số via vật lý | 763 | 708 |
| Via GND, đã tính trong tổng trên | 257 | 271 |
| Tổng chiều dài đoạn dây theo đường tâm (mm) | 6201.01 | 5952.20 |

Đã chỉnh cả các đường cũ nằm chắn hành lang đi dây, gồm DIR và SDA, IO0 và IO6, cùng các nhánh KEY, BZ và IO8. Các vai đồng tại U8.4, U8.6 và U4.4 đã được vát lại trên mặt linh kiện.
