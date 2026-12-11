# PCB máy in · EasyEDA Pro R2

**Kết quả sau khi mở PCB, đổ lại đồng và chạy DRC bằng EasyEDA Pro CLI: 0 vi phạm, 0 đường hở, 0 mục kiểm bị lỗi.** Bản đối chứng dùng hình học trước khi đi lại và cùng cấu hình DRC, bao gồm 25 ánh xạ bề rộng theo net. Bản đối chứng có 212 vi phạm, trong đó có 39 trường hợp khoảng cách bằng 0.

| Hạng mục | Kết quả R2 |
|---|---|
| Bản vẽ và linh kiện | 4 trang sơ đồ giữ nguyên mã băm. 264 linh kiện PCB khớp device và footprint. 810/810 chân giữa sơ đồ và PCB có cùng net. |
| Phạm vi đi dây | 40 net có thay đổi track hoặc via. Đã xử lý vùng buck, driver motor, USB, I/O và đường mass vỏ Ethernet. |
| ETH_CHASSIS–GND | Đo đồng cố định và đồng đổ lại ở cả 4 lớp. Nhỏ nhất 2,0631 mm, yêu cầu 2,04 mm. |
| Ethernet W5500 | Sáu net MDI trên F.Cu, bề rộng 0,215 mm, 0 via. TX+ và TX− cùng 16,76190 mm. RX+ 17,75350 mm và RX− 17,69885 mm tính qua điện trở nối tiếp. Lệch RX 0,05466 mm. Khoảng đồng TX tới RX nhỏ nhất đo được 0,52119 mm. |
| GND tham chiếu của MDI | Ngoài vùng cách ly ở MagJack, phần đường tâm không chiếu lên In1.GND tối đa 0,00359 mm trên từng net theo mô hình hình học. Trong vùng cách ly, dự án chủ ý chặn đồng GND. |
| Số via qua tuyến | Đã lần 107/107 tuyến ngoài nguồn trong danh sách chức năng của dự án, gồm 70 tuyến thuộc nhóm tín hiệu. Trên mỗi tuyến có đường nối qua tối đa 5 via. Đếm cả các đoạn qua linh kiện nối tiếp theo sơ đồ. |
| Gói EasyEDA xuất ra | Đã giải nén và khớp toàn bộ 17.864 bản ghi PCB với project đã kiểm DRC, gồm đường đồng, via, vùng cấm, linh kiện và rule. |

### Các vùng đã chỉnh

- **Nguồn buck.** Dời L1 để giải phóng lỗ M3, nối lại hai đầu cuộn cảm bằng đồng 1,20 mm và 1,50 mm. Vị trí và kích thước khoan của các via trên net đầu vào 24 V và VMOTOR khớp bản trước khi đi lại.
- **U8/U9.** Dời via MOTOR_EN cùng điện trở lân cận, đi lại CL và KEY ở hàng chân U9. Các tuyến IO0, DI1, LAT và một đầu ra cảm biến được chuyển hành lang hoặc chuyển lớp để đạt khoảng hở tại tụ.
- **USB và Ethernet.** Điều chỉnh hai dây USB tại S2, giữ D12 trên đường D− và nối ngắn về via GND. Bổ sung vùng cấm đổ đồng quanh ETH_CHASSIS và chỉnh nhánh đồng ở B.Cu cạnh vỏ USB.

### Phạm vi xác nhận

Các ưu tiên P0–P3, căn cứ từng quy tắc và cách giải quyết xung đột nằm trong [Quy-tac-PCB.md](Quy-tac-PCB.md). [Kiem-tra-R2.json](Kiem-tra-R2.json) chứa phép đo theo lớp, theo net, theo tuyến và mã băm của gói xuất. Các phép đo khoảng cách ngoài DRC dùng hình học pad và đa giác hóa các cung tròn.

Trở kháng vi sai cần được đối chiếu với stackup đồng và điện môi thực tế của xưởng. Khả năng tải dòng, nhiệt độ L1/driver và EMC chưa được đo trên phần cứng. Kiểm tra chi tiết mặt phẳng hồi trong báo cáo này tập trung vào Ethernet MDI.
