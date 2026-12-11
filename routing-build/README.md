# Khôi phục PCB theo phiên bản

Lệnh khôi phục motor tạo PCB hiện hành, bao gồm lần chỉnh cặp USB‑B tại PUSB1. [Ảnh và số đo](../USB-B-REVIEW.md)

Lệnh khôi phục motor trong bảng tạo bản PCB sau khi rà soát đường mạch trên bốn lớp. [Bản rà soát hiện hành](../ROUTING-REVIEW.md)

Chạy lệnh trong thư mục project bằng Python 3. Mỗi lệnh tạo một bản PCB riêng và đối chiếu SHA-256 với mốc tương ứng.

| Mốc thiết kế | Lệnh khôi phục |
|---|---|
| Motor TB6600HG và các khối đã đi dây | `python routing-build/rebuild_motor.py pcb-motor.kicad_pcb` |
| CH340X, ESP32 và khối Ethernet | `python routing-build/rebuild_ch340.py pcb-ch340.kicad_pcb` |
| Ethernet ETH-02, đầu in và nguồn | `python routing-build/rebuild_ethernet.py pcb-ethernet.kicad_pcb` |
| Đầu in và nguồn | `python routing-build/rebuild_printer.py pcb-dau-in.kicad_pcb` |
| Nguồn đã duyệt | `python routing-build/rebuild_power.py pcb-nguon.kicad_pcb` |

Các bản PCB được khôi phục với vùng đồng đã đổ tại từng thời điểm. [Bảng SHA-256 của bản giao hiện tại](../verification/delivery-hashes.json)
