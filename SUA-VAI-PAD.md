# Bản sửa vai pad sau báo cáo lần 2

Đã sửa đồng F.Cu tại toàn bộ 31 lối vào pad SMD được đánh dấu trong [báo cáo đối chiếu](DOI-CHIEU-REPORT-LAN-2.md). Mã PCB sau sửa là `879756590aaf41600477cb85eabeb8892dd1d4822640b328c46d89fd639e061c`; mã trước sửa là `f7afc61f8cc6e4e20688c2ad2301481cd60d9319889096f43dc65b6d5f73356a`.

| Vị trí | Góc nhỏ nhất trước sửa | Góc nhỏ nhất sau sửa |
|---|---:|---:|
| C21.2 · 3.3VA | 90° | 135° |
| R102.2 · OUT của U13 | 90° | 135° |
| R105.2 · OUT của U14 | 90° | 135° |
| M1.12 · IO8 | 90° | 135° |

![Trước và sau tại bốn vai pad](previews/vai-pad-truoc-sau.png)

So sánh hai PCB bằng KiCad cho thấy có 49 polygon đồng bổ sung trên F.Cu. Cả 2.163 đoạn dây, 706 via, vị trí linh kiện, pad, net và nhóm kết nối của pad đều trùng với bản trước. Sau khi KiCad đổ lại đồng và lưu PCB, phép quét cùng net/lớp tìm được 0/667 lối vào SMD rộng hơn dây có góc lõm dưới 134,999° theo bộ lọc cạnh từ 0,03 mm. Lặp lại phép đo ở 31 vị trí với cạnh từ 0,003 mm cũng cho 0 vị trí dưới ngưỡng. Sai số số học 0,001° phục vụ so sánh với hình đa giác KiCad. [Bảng đo từng pad](verification/repair-pad/mesures.csv) · [Kết quả toàn bo](verification/repair-pad/controle-cuivre.txt)

ERC, DRC sau refill, số kết nối hở và số sai khác schematic–PCB đều bằng 0 theo cấu hình dự án. Kiểm tra phụ ghi nhận 0 đầu dây cụt và 0 via tín hiệu chỉ nối một lớp. [DRC](verification/repair-pad/drc.json) · [ERC](verification/repair-pad/erc.json) · [Via và đường hồi](verification/repair-pad/controle-vias.txt)

Các góc gần pad xuyên lỗ và via ngoài danh sách SMD tiếp tục chờ phân loại theo E08c/E08d. Hồ sơ E03 trên bản trước còn 56 net thiếu bằng chứng đường hồi. Các phép đo lại ở lần này được ghi riêng trong bảng rule. [Bảng hiện hành](verification/pcb-rules-current.csv) · [Ảnh bốn lớp](previews/board-4-layers.png)
