# IO0 và IO6 sau khi đổ đồng

Ngày 11/12/2026. Bản người dùng lưu `987c07666d0f`, bản bàn giao `4ca0ec0f8146`.

| Net | Chiều dài đồng trước → sau (tổng mọi nhánh) | Via trên đường giữa hai chân | Đường hồi GND |
| --- | --- | --- | --- |
| IO0 | 125,95 → 126,80 mm | 0–5 (6 via trên toàn net phân nhánh) | Đạt E03 |
| IO6 | 124,55 → 122,37 mm | 5 từ M1.6 tới U8.4 | Đạt E03 |

IO6 giữ tuyến người dùng vừa sửa. Tại IO0, đã dời các miếng đồng vát mặt trên và mặt dưới đi theo via, nắn tâm via từ (18,923; 49,530) về (18,875; 49,530) mm để bỏ đoạn chéo 0,048 mm theo mỗi trục. Đã rà các góc tại pad/via với hai thang 0,03 và 0,06 mm. Đã đồng bộ các trường linh kiện của L1 và Q2–Q4 từ schematic sang footprint.

KiCad 10.0.6 báo 0 vi phạm DRC, 0 kết nối hở và 0 sai khác schematic–PCB. KiCad cảnh báo giới hạn 8 vòng lặp khi đổ đồng. Hai lần đổ từ file đã lưu cho cùng SHA-256. Đồng trong vùng cách ly J4 khớp từng lớp với bản duyệt. [DRC](verification/io0-io6/DRC.json) · [Kiểm tra lần hai](verification/io0-io6/refill-drc.json) · [Đường hồi](verification/io0-io6/E03.json) · [Via theo từng cặp chân](verification/io0-io6/via-paths.json) · [Ảnh bốn lớp](previews/board-4-layers.png).
