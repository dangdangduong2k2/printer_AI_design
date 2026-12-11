# Kết quả sửa PCB theo báo cáo lần 3

PCB ngày 10/12/2026 có mã `3e64d1fb9767f57eb6a73a2b17bc8e02c81540a6d7cb69895dd912617002d094`. [Báo cáo độc lập trước khi sửa](report.md) đánh giá bản `879756590aaf`. [Ảnh cả bốn lớp](previews/board-4-layers.png) · [Bảng kiểm 36 quy tắc](verification/pcb-rules-current.csv).

## Góc đồng và đường tín hiệu

Đã sửa đủ 224 vị trí trong báo cáo, gồm 97 lối dây vào pad SMD, 59 lối vào pad xuyên lỗ và 68 lối vào via. Phép kiểm cũ dựa trên hai cạnh liền kề của đa giác đã bỏ sót một số vai vẫn nhọn. Lần này phép kiểm đo hướng biên đồng sau khi đi 0,03 mm và 0,06 mm về hai phía. Trên bản sau refill, ở cả hai thang đo đều có 0/1.377 lối vào dưới 134,999° (135° với sai số số học 0,001°). [224 tọa độ trước và sau](verification/report3/224-vi-tri.csv) · [Phép đo 0,03 mm](verification/report3/goc-003.txt) · [Phép đo 0,06 mm](verification/report3/goc-006.txt).

Đã bỏ nhánh EN trùng cạnh C16, đưa trục dây qua tâm via, sửa các vai đồng tại J4 và khe giữa via với dây MOSI ở B.Cu. Hai đường MOTOR_EN và W5500_RST ngắn đi lần lượt 0,311 mm và 0,253 mm. Sàng lọc 861 chuỗi dây cùng lớp, gồm các đoạn chồng lấn nhau. Kiểm 105 đường chức năng và 120 nhánh phụ theo phương án linh kiện được lắp, tất cả đều có tối đa 5 via. Phép đếm theo mọi cặp chân có hai đường qua trở DNP R118/R119. [Hình trước và sau](previews/report3-truoc-sau.png) · [Các đoạn rút ngắn](verification/report3/rut-ngan-day.json) · [Số via](verification/report3/gioi-han-via.json).

Ngoài lối dây vào chân và via, phép quét 0,03 mm còn thấy 703 góc dưới 130° trên biên vùng đổ. Phân loại hình học ghi nhận 388 góc ở biên gần pad/via cùng net, 37 ở vùng khoảng hở và 278 ở biên xa chỗ dây gặp polygon. Tọa độ được giữ lại để rà E04c khi chỉnh các vùng này. [Danh sách biên đồng](verification/report3/bien-polygon.csv).

## Đường hồi và cấp nguồn

Đã bổ sung 21 via GND cùng 84 vùng GND cục bộ và 8 đoạn GND chạy cạnh dây ở mặt dưới. Số net có bằng chứng đường hồi tăng từ 75 lên 77/131. Phép quét điểm chuyển lớp xác nhận 168/234 điểm, trước đó là 153/234. Còn 54 net và 66 điểm chuyển lớp thiếu bằng chứng. Tất cả 177 pad mass thuộc cùng một cụm kết nối. Kết quả E03 được chốt theo từng net dựa trên biên đồng đã đổ và điểm tiếp xúc thực. [Danh sách từng net](verification/report3/duong-hoi-GND.csv) · [Số liệu đường hồi](verification/report3/gnd-raw.json).

Sáu hành lang nguồn sau refill đều giữ đủ bề rộng đã duyệt. Hai nhánh cấp TB6600 đi qua từng cụm 12 via, qua C26/C50 rồi tới U3.6/U3.20. Khi cắt thử đồng tại pad nguồn của tụ, đường tắt quanh tụ bằng 0. Phép cắt tương tự tại C13 và C14 xác nhận trình tự cấp ESP32. Đã lần đường mass cục bộ từ 9 tụ đến IC. [Nguồn motor](verification/report3/nguon-motor.json) · [Nguồn và cặp vi sai](verification/report3/do-nguon-va-cap-vi-sai.json) · [Đường hồi của tụ](verification/report3/tu-bypass.json).

KiCad 10.0.6 báo 0 DRC, 0 kết nối hở, 0 sai khác giữa schematic và PCB, 0 ERC trên bốn sheet theo cấu hình của dự án. Toàn bộ cặp USB/Ethernet có 0 via. Plane lấn vùng cách ly J4 bằng 0 mm² trên cả bốn lớp. Kiểm tra tùy chọn về loại footprint của U1 đang tắt trong cấu hình dự án. U1 là linh kiện SMD có lỗ dẫn nhiệt, thuộc tính lắp và lỗ nhiệt được giữ theo thiết kế. [DRC](verification/report3/drc.json) · [ERC](verification/report3/erc.json).

Các mục cần thử tải thật, xác nhận trở kháng xưởng, lắp cáp hoặc đối chiếu vỏ vẫn ghi rõ trong bảng quy tắc. Hình học PCB hiện có chưa chứng minh toàn bộ E03 hoặc mọi phương án tối ưu E08e. [Bảng trạng thái](verification/pcb-rules-current.csv).
