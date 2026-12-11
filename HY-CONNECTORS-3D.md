# Bổ sung model3D P2–P8

Đã thay bảy khối bao vàng bằng model đầu cắm HY đứng có vỏ trắng, ngàm và tiếp điểm kim loại. Footprint, pad, net và tọa độ PCB giữ nguyên; có kiểm tra so sánh toàn bộ dữ liệu không liên quan3D trước/sau.

| Vị trí | Model | Nguồn CAD |
|---|---|---|
|P4/P7/P8|HY-2A,2 chân|[BOOMELE C146062](https://www.lcsc.com/product-detail/C146062.html)|
|P6|HY-3A,3 chân|[BOOMELE C146063](https://www.lcsc.com/product-detail/C146063.html)|
|P2/P5|HY-4A,4 chân|[BOOMELE C146064](https://www.lcsc.com/product-detail/C146064.html)|
|P3|HY-5A,5 chân|[BOOMELE C146065](https://www.lcsc.com/product-detail/C146065.html)|

Các model này là model cùng họ cho linh kiệnOEM mua tại Thế Giới IC; không đổi mã mua hàng trongBOM. Bước chân2mm và số chân khớp footprint. Model dài6/8/10/12mm, sâu5,1mm; cao8,1mm, chênh0,1mm so với bản vẽTGIC8mm. Mô hình có chiều sâu/ngàm thực, nhưng chưa chứng nhận trùng tuyệt đối với lô hàngOEM.

Đã sửa lệch datum của model nguồn: xoayZ180°, dịchX+0,00265mm,Y+0,85mm(5P:+0,851mm); riêng3P hạZ0,1999mm để đáy vỏ chạm mặtbo. Kiểm tra tâm chân kim loại so với tâm pad sai số<0,002mm. Giữ courtyard dự phòng củaTGIC; không thu nhỏ khoảng chừa dựa vào model cùng họ.

P1 đã bổ sung model đúng mã F-FPC1M12P-B310; xem [P1-CONNECTOR.md](P1-CONNECTOR.md).

![Các biến thể đầu cắm HY](pcb-previews/hy-connectors-3d.png)

Xem [3D bo chính](pcb-previews/board-3d.png). Chi tiết kiểm tra:`verification/hy-3d-alignment.json`.
