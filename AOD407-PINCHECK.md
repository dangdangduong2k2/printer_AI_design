# Q1 / AOD407 — đối chiếu chân

Đã sửa **footprint và model3D** từTO-252-3_TabPin2 sang **TO-252-2**. AOD407 có hai chân dàiG/S, chân giữaD cắt ngắn và tab lớnD. Gán điện trước đó đúngG/D/S; sai khác nằm ở biến thể vỏ ba chân dài. Không đổi đường điện hoặc tráoG/S.

| Chân | Chức năng | Net PCB hiện tại |
|---|---|---|
|1|Gate|Net-(D2-A)|
|2/tab|Drain|/VH|
|3|Source|+24|

Nguồn:[datasheet AOS](https://www.aosmd.com/sites/default/files/res/datasheets/AOD407.pdf), [bản vẽTO252](https://www.aosmd.com/sites/default/files/res/package/TO252.pdf). BảnPDF datasheet cũng có trong `datasheets/AOD407-AOS.pdf`.

Nhìn từ mặt trên theo hình hãng, tab ở trên và hai chân dài hướng xuống: G bên trái, S bên phải. FootprintKiCad trong PCB được xoay về hướng chân bên trái, nênG ở góc trái trên, S ở góc trái dưới, tabD bên phải; không so số chân với ảnh bottom view. Padpaste không đánh số trên tab là cửa sổ kem hàn, không phải chân điện bổ sung.

Đã đối chiếu cả symbol, netlist, pad PCB và biến thể model. Đây không phải đánh giá công suất/nhiệt hoặc thử mạch thực.

![Pad Q1 nhìn từ mặt trên](pcb-previews/aod407-pincheck.png)
