# EN của ESP32 tại nút RESET S2

PCB sau sửa có SHA-256 `56b5b2692a55257540a0f129943fd570d1d583750e444af9c813e7a5397509dc`. Bản người dùng vừa lưu trước khi sửa có SHA-256 `4925275d8b503db7f6acaab2fdf1b56c9f2cb8bd33c445b0ba91e6d642d36c9d`.

Trên bản trước, hai đường EN từ cụm R40 tới nút S2 tạo vòng qua F.Cu và In2.Cu. Vòng đó nối lại cùng hai điểm mà không cấp thêm tải. EN và các chân của nó vẫn thông nên DRC chuẩn không phát hiện cách đi thừa này. Một via khác ở (23.500, 58.750) mm nằm trên nhánh cụt ngoài khung ảnh.

### So sánh đường tín hiệu

| Hạng mục | Trước sửa | Sau sửa |
|---|---:|---:|
| Via vật lý trên cả net EN | 6 | 4 |
| Via nối tiếp từ D6.1 tới M1.3 | 4 | 4 |
| Via nối tiếp trên toàn đường nạp U4.4 → D6 → M1.3 | 6 | 6 |
| Pad chức năng thuộc EN đã kiểm liên kết | 5 | 5 |

Các pad EN gồm chân ESP32 M1.3, trở kéo lên 10 kΩ R40.2, nút RESET S2.1, tụ 1 µF C16.2 và diode nạp tự động D6.1. Tọa độ tâm các via EN sau sửa, tính bằng mm, là (34.625, 60.0), (40.25, 58.25), (32.25, 57.625), (79.75, 25.75).

Lối nối ngang trên F.Cu từ S2 sang phía C16 cắt cả hai đường dữ liệu USB Host. Bản sửa giữ hình đồng của cặp USB D+/D− cùng đường IO42 người dùng đã chỉnh. Đoạn vượt cặp USB dùng lớp trong. Phương án trên mặt dưới còn phải xét polygon 3,3 V và mặt tham chiếu GND.

Đã kiểm tra các cặp pad EN trên đồng thực sau khi đổ lại. Toàn bộ linh kiện, kết nối pad và các đường dây thuộc net khác khớp bản người dùng lưu. DRC, hở mạch và sai khác schematic–PCB đều là 0 theo cấu hình project. Phép kiểm đường hồi kèm tọa độ bao phủ vùng sửa. Kết quả E03 đã ghi cho phần EN chạy xa trên B.Cu trong báo cáo toàn bo cần được theo dõi riêng.

Đường nạp tự động còn vượt E08e ở quy mô cả tuyến. Đoạn U4.4 → D6.2 dùng 2 via, sau đó D6.1 → M1.3 dùng 4 via.

[Ảnh EN trước và sau](previews/EN-truoc-sau.png) · [Bốn lớp của PCB này](previews/board-4-layers.png) · [Từng cặp pad và tọa độ via](verification/en-local.json) · [Đường hồi GND](verification/en-local-return.json) · [DRC và đối chiếu schematic](verification/en-local-drc.json)
