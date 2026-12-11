# Đối chiếu báo cáo rà chéo lần 2 · 10/12/2026

Đã kiểm bản PCB `f7afc61f8cc6` với schematic sau khi khôi phục nhãn đầu in và Ethernet. Trong 36 rule hiện hành, **20 đạt, 15 cần xác minh, 1 vi phạm**. Hai đánh giá thay đổi là E08d (vi phạm tại vai pad) và E08c (cần xác minh thêm biên đồng ở pad và via). Các mục còn lại kế thừa bảng theo cùng phiên bản PCB. [Báo cáo gốc](report.md) · [Bảng 36 rule](verification/pcb-rules-current.csv)

## Góc tại vai pad

KiCad hợp nhất dây, pad, via, đồng đổ và 1.759 hình đồng đồ họa theo net và lớp. Quét quanh lối vào với bán kính bằng nửa bề rộng dây cộng 0,30 mm, bỏ cạnh ngắn hơn 0,03 mm. Phép đo cũ chỉ xét vùng 0,025 mm nên bỏ sót góc ở cuối vai. E08d nêu mục tiêu 135° và yêu cầu xét cả hai vai.

| Pad trên F.Cu | Net | X, Y lối vào (mm) | Góc đo |
|---|---|---|---:|
| C21.2 | 3.3VA | 48,45 / 36,425 | 90° |
| R102.2 | Net-(U13-OUT) | 22,70 / 82,5875 | 90° |
| R105.2 | Net-(U14-OUT) | 44,70 / 82,5875 | 90° |
| M1.12 | /IO8 | 33,335 / 52,00 | 90° |

Ngưỡng sàng lọc 132° trong báo cáo gốc phát hiện 15/667 lối vào. Khi quét sát mục tiêu 135° (ngưỡng tính 134,999°), số tăng lên 31/667, gồm cả bốn vị trí trên. Trong 16 lối vào bổ sung, 13 có góc từ 132,16° đến 133,38° và ba chân U12 có kết quả 134,9989°, sát giới hạn độ chính xác của đa giác. Quét theo bán kính có thể bắt cả góc của hình đồng bên cạnh. Số 31 là danh sách để kiểm tra từng vai. [Ảnh vị trí](claude-review/tiles-v2b.png) · [31 lối vào và góc đo](verification/report-lan-2/vai-pad.csv)

E08c áp dụng cho cả pad và via. E08d áp dụng khi dây hẹp nhập pad rộng, kể cả pad xuyên lỗ có chuyển bề rộng. Báo cáo rà chéo nêu 229 góc gần pad và 72 gần via. Cần phân biệt điểm nối với cạnh do xấp xỉ cung tròn và các điểm trùng trên cùng một lối vào trước khi tính số vi phạm. R71.2 tiếp tuyến với vành via 3.3VA ở (58,625 / 21,70) mm, độ lấn đo được 0,00 mm. Kiểm tra tâm via phát hiện 0 vị trí có dây chỉ chạm lệch tâm. Ở nhánh D1-BOT, phép dò nhánh T gắn cờ một điểm nhưng biên đồng hợp nhất trong bán kính 1 mm có 0 góc lõm dưới 132°. [Đo đồng thực](verification/report-lan-2/do-dong.txt)

## Đường hồi và đường nguồn

- **E03.** Đã tái lập kết quả thiếu GND ở lớp kề khi lấy mẫu trên tim dây. F.Cu có 202,3 mm, B.Cu có 760,7 mm, In2.Cu có 1.095,4 mm. Theo hồ sơ xét cả đường hồi thay thế trên cùng bản PCB, 75/131 net và 153/234 chỗ đổi lớp đã có bằng chứng. 56 net và 81 chỗ đổi lớp còn mở. E03 cho phép GND đi qua lớp khác bằng via hoặc chân GND gần chỗ chuyển. Chỉ thấy plane +3,3 V hoặc +5 V chưa đủ chứng minh đường hồi. Các số chiều dài trên dùng để định vị, chưa xác định chiều dài phải đi lại. [Số đo](verification/report-lan-2/gnd-via.txt) · [Hồ sơ E03](verification/report10/gnd.json)
- **E05/E05a.** Chênh lệch hình đồng 0,517848 mm² nằm trên F.Cu của net 3.3VA trong vùng W5500. Vùng +24 V của U1 có chênh lệch bằng 0 trên cả bốn lớp. Số đo là diện tích khác biệt giữa hai hình đồng. Nó chưa chỉ ra riêng nguyên nhân C18 hoặc mức sụt áp. Hai mục tiếp tục chờ bằng chứng về đường cấp và hồi qua tụ. [Đối chiếu hình đồng](verification/report10/delta.json)
- **E08e.** Bảng theo cặp chân có 105 tuyến chính và 120 nhánh phụ trong giới hạn 5 via. Phép dò độc lập tái hiện hai kết quả 6–7 via khi đi xuyên qua nhánh điện trở DNP ở RV7. Kiểm tra đầu cụt và via tín hiệu chỉ nối một lớp đều cho kết quả 0. Phần tối ưu góc và đường vòng trên toàn bo vẫn mở. [Đếm via theo cặp chân](verification/report10/via-metrology.json)

## Kiểm tra KiCad và bàn giao

Đã chạy lại ERC trên bốn sheet và DRC có đổ lại đồng, kiểm tra toàn bộ lỗi track và đối chiếu schematic–PCB. Cả ERC, DRC, kết nối hở và sai khác schematic–PCB đều bằng 0 theo cấu hình dự án. Kiểm tra tùy chọn về kiểu footprint ở lần kiểm mở rộng trước có một cảnh báo tại U1 vì pad xuyên lỗ ở vùng nhiệt. [ERC](verification/report-lan-2/erc.json) · [DRC](verification/report-lan-2/drc.json) · [Cảnh báo U1](verification/report10/extended-drc.json)

Các số liệu tải thực, trở kháng xưởng, lỗ trái, chiều cao SW1, mã linh kiện còn mở và thử cảm biến trên vật liệu thật vẫn ghi trong bảng 36 rule. Lần đối chiếu này chỉ cập nhật hồ sơ. File schematic và PCB bàn giao giữ nguyên.

Khi bắt đầu kiểm, 334/336 tệp khớp bảng mã băm. Bản độc lập lần 2 đã thay report.md trong thư mục bàn giao và thiếu log audit2.txt của lần 1. Đã đồng bộ báo cáo lần 2 và ảnh với ZIP, giữ bản lần 1 và log cũ để truy vết. PCB chính, PCB trong ZIP và bản khôi phục XZ có cùng SHA-256. [Bản độc lập lần 1](claude-review/report-v1.md) · [Mã băm bàn giao](verification/delivery-hashes.json)
