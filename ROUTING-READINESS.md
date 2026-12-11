> Trạng thái mới: nguồn đã đổi sang vùng đồng và sắp lại tụ lọc, chờ duyệt. Xem POWER-REVIEW.md. Phần khảo sát bên dưới là lịch sử trước bản sửa này.

> Cập nhật: phần nguồn đã được bố trí lại và đi dây để duyệt. Báo cáo bên dưới là khảo sát trước routing; trạng thái mới ở POWER-REVIEW.md. Điện trở USB và các đường tín hiệu/GND còn chờ bước tiếp theo.

# Kiểm tra bố trí trước đi dây — 08/12/2026

**Chưa đạt để chốt placement và bắt đầu routing.** Đã chia khối và kiểm tra cơ khí; chưa hoàn tất bố trí theo vòng dòng, đường hồi GND và các kết nối nhạy nhiễu. Board hiện có 0 track, 0 via, 0 zone; DRC còn 499 kết nối chưa đi dây. Không xem 3D đẹp hoặc không chồng courtyard là bằng chứng đi dây đúng.

Các vấn đề xác định trên file hiện tại:

| Khối | Bằng chứng từ pad/net | Cần sửa trước routing |
|---|---|---|
| Buck TPS5430 | Chân PH U1.8 ở bên trái nhưng L1 ở bên phải; khoảng cách thẳng PH–L1 khoảng 10,32 mm. C1 BOOT–PH nằm phía trên: hai đầu cách chân IC tương ứng khoảng 7,18/11,41 mm. C9/C10 cách VIN khoảng 8,64/9,00 mm. | Sắp lại U1, C9/C10, D1, C1, L1 thành vòng chuyển mạch ngắn; nối GND tụ đầu vào sát power ground, giữ đường feedback xa PH. |
| W5500 | C19–C22 nằm bên phải IC trong khi nhiều chân 3.3VA ở cạnh trái/trên. Dữ liệu khoảng cách từng tụ xem JSON. | Phân tụ theo từng chân cấp nguồn, đặt TOCAP/1V2O đúng bên chân; giữ cặp Ethernet và nhánh thạch anh ngắn, không bị SPI chặn. |
| USB của ESP32 | R84/R86 ở gần cổng, cách chân D−/D+ của M1 khoảng 38,6/37,6 mm theo đường thẳng. | Đưa hai điện trở nối tiếp về gần chân USB của ESP32; giữ bảo vệ ESD ở đầu cổng; dành hành lang cho cặp D+/D−. |
| Motor | C26/C50 cách chân VM tương ứng 7,05 mm; R11/R12 cách NFA/NFB khoảng 4,04/4,16 mm. | Kiểm tra khả năng đặt tụ VM sát chân hơn, đường Kelvin của sense, đường hồi dòng công suất và vùng tản nhiệt trước chốt. |
| ESP32 | C14 cách chân nguồn module khoảng 4,60 mm. | Cải thiện đường cấp nguồn/tụ sát module, tách khỏi dòng motor; vị trí SPI/Ethernet phải xét đồng thời với USB. |

Các khoảng cách trên đo từ tâm pad, là cận dưới đường nối; không phải chiều dài đường đồng và không phải ngưỡng đạt/trượt của hãng. Không kết luận nhiễu/tải dòng bằng khoảng cách này.

Các điểm có cơ sở để giữ: hàng cổng theo cơ khí; khu nguồn/motor bên phải và cảm biến phía dưới; W5500 hướng MDI về RJ45; tụ comparator gần chân cấp nguồn (~2,14 mm); C69 gần VCC TCA9535 (~2,66 mm). Tuy nhiên vẫn cần đường hồi GND và via thực tế.

Kế hoạch 4 lớp cần triển khai: L1 linh kiện/tín hiệu quan trọng; L2 mặt GND liên tục dưới phần logic; L3 phân phối nguồn và vùng GND phù hợp; L4 tín hiệu phụ có đường hồi được kiểm soát. Tuân thủ vùng cách ly dưới magnetics/RJ45 theo hãng, không cắt mặt tham chiếu dưới các cặp tín hiệu. Hiện chưa có plane/zone nên chưa kiểm chứng được vòng hồi dòng. Cần stackup của nhà sản xuất để tính impedance/width, rồi kiểm tra DRC, continuity, dòng/độ sụt áp và nhiệt.

Chưa thực hiện: routing thử, SI/PI, phân tích EMC, dòng copper, thermal/heatsink, impedance và PCB-vs-schematic parity toàn bộ. DRC còn 34 lỗi/2 cảnh báo cũ, cần sửa trước sản xuất.

Nguồn kỹ thuật: [TI TPS5430, mục Layout](https://www.ti.com/lit/ds/symlink/tps5430.pdf), [WIZnet Hardware Design Guide](https://docs.wiznet.io/Design-Guide/hardware_design_guide), [Espressif ESP32-S3 PCB Layout](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html).

Báo cáo dữ liệu: `verification/routing-readiness.json`. Việc chỉnh DB9/model SW1 trong lần này không khắc phục các vấn đề placement điện ở trên.
