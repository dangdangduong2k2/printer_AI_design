# Nối thẳng ngưỡng cảm biến ribbon và hai kênh GAP

Bản PCB `b016449cdbf503a1590ee0baeac725588c5dd092c9c9b0a497c8236d503211de`. Đã nối thẳng ba cặp pad trên F.Cu. Mỗi đoạn rộng 0,20 mm, có 0 góc bẻ và 0 via, với hai đầu chuyển bề rộng bằng vai đồng vát 45°.

![Đường RB_SET trên lớp mặt, trước và sau khi sửa](previews/RB-SET-truoc-sau.png)

| Kênh | Hai chân | Chiều dài cũ | Chiều dài mới | Góc bẻ |
|---|---|---:|---:|---:|
| Ribbon RB_SET | R107.1 → R115.2 | 4,914 mm | 2,588 mm | 6 → 0 |
| GAP1 G1_SET | R101.1 → R109.2 | 4,987 mm | 2,588 mm | 6 → 0 |
| GAP2 G2_SET | R104.1 → R112.2 | 4,987 mm | 2,588 mm | 6 → 0 |

Chiều dài được đo theo đường tâm dây và gồm cả phần đi vào pad. Trong cả ba trường hợp, hai tâm lệch ngang 0,0875 mm. Trục dây nằm trong bề rộng sử dụng được của cả hai pad. Khoảng hở nhỏ nhất từ dây mới và phần vai mới tới đồng khác net là 1,093 mm ở RB_SET, 0,973 mm ở G1_SET và 0,5725 mm ở G2_SET.

## Kiểm tra sau khi đổ đồng

In1.Cu có GND liên tục ngay dưới toàn bộ phần đồng mới ở cả ba vị trí. Các vùng đồng đã đổ trên bốn lớp có cùng hình dạng như bản trước. Kết nối của từng nhóm pad và vị trí linh kiện trùng với bản trước. KiCad báo 0 vi phạm DRC theo cấu hình dự án, 0 hở mạch, 0 sai khác schematic và 0 vi phạm ERC. [Số đo và tọa độ từng nhánh](verification/rb-set.json) · [DRC](verification/rb-set-drc.json) · [ERC](verification/rb-set-erc.json).

## Đính chính E08e

Lần rà bản `d9e67cb2939c` đã loại nhóm cảm biến khỏi bước tìm đường vòng và cho E08e đạt dựa trên số via. Ba đoạn ở trên vi phạm phần tối ưu góc của E08e ngay trên bản đó. Kết quả về giới hạn 5 via và kết quả tối ưu góc là hai phép kiểm độc lập.

Ở bản mới, đã sàng lọc lại 169 đoạn nối trực tiếp giữa hai pad trên F.Cu. Phép thử xét các cặp gần thẳng hàng, lệch trục tối đa 0,15 mm, dài tối đa 12 mm, có ít nhất hai góc và có thể rút ngắn từ 0,25 mm. Có 17 trường hợp trước khi sửa. Sau khi sửa, 14 đường thẳng đề xuất còn lại đều gặp đồng khác net. Đã xác minh ba nhánh cảm biến đạt tiêu chí về góc. Những kiểu tuyến khác vẫn cần phép kiểm riêng để chốt E08e cho toàn bo. [Danh sách các cặp pad và vật cản](verification/rb-set-similar.json).

[Ảnh cả bốn lớp](previews/board-4-layers.png)
