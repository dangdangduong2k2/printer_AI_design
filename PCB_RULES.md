# Quy tắc thiết kế schematic và PCB

**Đã chốt ngày 10/12/2026.** Bộ quy tắc gồm 36 mã dùng chung. Mã cũ được giữ ở những mục còn hiệu lực để các dự án tiếp tục tra cứu được.

Người dùng chọn cách trình bày từng khối schematic bằng dây nối trực tiếp hoặc nhãn net.

**Hiệu lực bắt buộc.** Khi một quy tắc có điều kiện áp dụng trên bo, thiết kế phải đáp ứng quy tắc đó. Nếu phát hiện vi phạm, sửa thiết kế và kiểm tra lại trước khi chốt phần việc. Nếu yêu cầu mới mâu thuẫn với quy tắc đã chốt, dừng phần việc liên quan và nêu rõ mã quy tắc cùng điểm mâu thuẫn. Chỉ thay đổi nội dung hoặc phạm vi của quy tắc khi người dùng chốt rõ thay đổi đó.

**Ưu tiên cao nhất khi chọn phương án đi dây (E08e).** Chủ động chỉnh cả dây, via và polygon đã có khi việc đó giúp các tuyến đi gọn hơn. Quyền chỉnh áp dụng cho cả hình đồng đã đi trước hoặc đã chỉnh tay. Chọn và áp dụng phương án tốt hơn khi đã xác nhận tuyến cũ, tuyến mới và các vùng đồng bị tác động đều đáp ứng mọi quy tắc áp dụng. Những chỉnh sửa đáp ứng điều kiện này đã được phép thực hiện. [Cách so sánh và kiểm tra](#e08e).

Mỗi quy tắc mô tả một tình huống thiết kế, cách xử lý và cách kiểm tra. Khi áp dụng cho một bo, ghi mã linh kiện, số chân, tên net, lớp đồng, kích thước, số lượng via và các giới hạn đã chốt vào tài liệu quyết định của bo đó, kèm mã quy tắc liên quan.

Khi bắt đầu dự án mới, dùng bộ quy tắc này cùng schematic, BOM và yêu cầu cơ khí của chính dự án. Chọn các quy tắc phù hợp với những khối thực sự có trên bo. Mỗi phụ lục áp dụng chỉ có hiệu lực với bo được nêu trong phụ lục.

## Đường nguồn và tín hiệu

| Mã | Quy tắc | Cách kiểm tra |
|---|---|---|
| E01 | Đi dây theo chức năng của mạch. Lần đường dòng từ nguồn qua từng phần tử tới tải và tìm đường hồi tương ứng. | Đối chiếu sơ đồ nguyên lý với đường đồng thực, kể cả đường qua lớp khác. |
| E02 | Đi nguồn trước tín hiệu. Xác định trên schematic nguồn nào cấp cho tầng nào, rồi đi từ đầu vào qua từng tầng đến tải. Giữa các nhánh độc lập, ưu tiên nhánh điện áp cao trước. Sau khi duyệt nguồn, đi tín hiệu theo từng khối chức năng. | Bo một nguồn chỉ cần lần đường cấp tới các tải. Bo có tầng hạ áp hoặc nâng áp thì lần cả đầu vào và đầu ra của từng tầng theo chiều cấp nguồn thực tế. |
| E03 | Dành mặt phẳng tham chiếu và hành lang dòng hồi ngay khi xếp linh kiện. Có thể hoàn thiện đồng GND sau các khối đã đi dây. Giữ đường hồi GND liên tục và gần tuyến tín hiệu để vòng dòng nhỏ. Đường hồi có thể đi trên một hoặc nhiều lớp, kể cả khi dây tín hiệu ở nguyên lớp. Tại nơi dòng hồi cần đổi lớp, nối các vùng đồng bằng via stitching GND hoặc chân xuyên lỗ GND gần điểm chuyển. Nếu dòng hồi quay về lớp cũ, nối về gần điểm quay lại. Khi tín hiệu đổi lớp nhưng hai đoạn vẫn tham chiếu cùng một vùng GND liền, có thể giữ đường hồi ngay trên vùng đó. | Sau khi đổ đồng, lần đường hồi dọc tuyến, quanh tụ bypass và tại từng chỗ đổi lớp. Nếu gặp khe trên lớp đang xét, kiểm tra đường đồng ở lớp khác hoặc bên cạnh dây, độ gần với tín hiệu và tiếp xúc thực của từng vành via hoặc chân xuyên lỗ với các vùng GND liên quan. Ghi đạt khi xác nhận được toàn bộ đường hồi gần tín hiệu. Ghi cần xác minh khi chưa lần được đường thay thế. Ghi vi phạm khi đã xác nhận đường hồi bị gián đoạn hoặc buộc đi vòng xa. |
| E04 | Ưu tiên polygon cho đoạn phân phối nguồn mang dòng lớn. Chọn hình dạng theo đường dòng và giới hạn diện tích đồng của nút mạch. | Sau khi đổ đồng, kiểm tra cổ thắt, chấu nối nhiệt, cụm via và các chỗ vùng đồng bị chia cắt. |
| E04b | Khi đường nguồn đổi lớp, chọn số via, đường kính lỗ và bề rộng đồng theo dòng của nhánh, sụt áp, nhiệt cho phép, công nghệ chế tạo và mức tối thiểu đã chốt cho bo. Dùng cụm via khi cần chia dòng. Nếu cả hai phía của phần tử đóng cắt công suất đều cần chuyển tải qua cụm via, mỗi net dùng cụm riêng. Với via xuyên thông thường, đặt cụm ngoài pad hàn. | Sau khi đổ đồng, kiểm tra từng vành via mang tải tiếp xúc đặc với cả lớp cấp và lớp nhận. Đo cổ đồng trước và sau cụm. Với nút đóng cắt nhanh, kiểm cả giới hạn diện tích đồng của linh kiện. |
| E04c | Khi đường nguồn nhập vào polygon hoặc vùng đồng bao cụm via và tạo khe lõm nhọn, lấp khe bằng đồng cùng net. Tạo một cạnh vát 45° liên tục giữa mép đường cấp và mép vùng đồng, trong phạm vi khoảng hở và vùng cấm cho phép. | Xem biên đồng sau khi đổ lại. Hai đầu cạnh vát phải chuyển tiếp thành góc tù, giữ đủ tiết diện dẫn dòng và khoảng cách tới net khác. |
| E05 | Đặt tụ bypass sát cặp chân nguồn và chân hồi của tải. Đưa nguồn tới vùng pad tụ rồi tới chân cấp theo sơ đồ ứng dụng của linh kiện. | Lần cả đường cấp lẫn đường hồi để kiểm tra vòng dòng cục bộ. |
| E05a | Khi thiết kế quy định đường cấp lần lượt qua pad của các tụ mắc song song, giữ thứ tự đó cả khi đi cùng lớp lẫn khi đổi lớp. Với nhánh công suất cấp qua cụm via đến IC có tụ bypass cục bộ, kéo polygon liền theo thứ tự **cụm via → pad nguồn của tụ → chân nguồn IC**. Giữ bề rộng theo tải đến sát chân, vát 45° tại nơi phải thu hẹp. | Rà mọi lớp để phát hiện nhánh cấp tắt bỏ qua pad tụ. Đo cổ đồng, kiểm đường hồi của tụ và tiếp xúc trên hai lớp của từng via mang dòng. |
| E07 | Giữ riêng hai phía của phần tử lọc, bảo vệ hoặc cách ly theo schematic. | Kiểm tra net của pad, trace, via và polygon để phát hiện đường đồng nối tắt phần tử. |

## Góc dây, pad và via

| Mã | Quy tắc | Cách kiểm tra |
|---|---|---|
| E08a | Khi đường dây đổi từ ngang sang dọc, thay góc vuông bằng một đoạn chéo 45° cùng bề rộng. Vát cả mép trong và mép ngoài. | Kiểm tra bề rộng đều qua chỗ rẽ và bỏ đoạn đồng cũ có thể tạo góc vuông hoặc vòng thừa. |
| E08b | Ở nhánh chữ T, giữ trục đường chính thẳng và chêm kín đồng 45° vào cả hai góc lõm. Áp dụng cả khi nhánh nhập vào polygon. | Kiểm tra hai phía của điểm rẽ, khoảng hở với net bên cạnh và các khe tam giác còn sót. |
| E08c | Khi dây nối vào pad hoặc via, căn thẳng nhánh và chỉ chêm phần còn lõm trên biên đồng thực. Giữ vị trí linh kiện và thứ tự cấp nguồn đã chốt. | Đổ lại đồng, xem hình pad, dây và via sau khi hợp nhất, rồi kiểm tra kết nối và DRC. |
| E08d | Tại chỗ dây hẹp nhập vào pad rộng, căn dây theo trục ra/vào pad. Vát 45° ở mỗi vai chuyển bề rộng để các mép gặp nhau ở góc tù 135°. | Rà cả hai vai từ mép pad tới cổ dây. Giữ bề rộng cổ và khoảng hở, tránh mép thắt rồi phình lại. |
| E08e | Giữa hai điểm nối, ưu tiên một đoạn thẳng khi hướng đi, khoảng hở và yêu cầu điện cho phép. Chỉ đổi hướng khi cần. Nếu hai điểm lệch trục, chọn đường có ít góc bẻ nhất trong các phương án đáp ứng đầy đủ ràng buộc. Ra/vào pad theo trục phù hợp, bỏ đoạn vượt trục rồi quay lại. Nếu hai nhánh gặp ngay tại via tạo khe nhọn, dời điểm rẽ khỏi via, giữ trục chính thẳng và vát 45° ở cả hai vai. Xét cả tuyến và từng nhánh giữa các điểm nối chức năng. Bỏ nhánh cụt không phục vụ chức năng. Loại đường vòng, đoạn lùi hoặc cặp via đổi lớp rồi trở lại nếu có đường trực tiếp hơn vẫn đáp ứng các ràng buộc điện và hình học. Mỗi đường từ chân phát đến từng chân nhận dùng tối đa số via tín hiệu đã chốt cho bo. Đường hồi GND liên tục theo E03 có ưu tiên cao hơn. Khi chưa đạt cả hai điều kiện, thử đổi hành lang đi dây hoặc bố trí linh kiện. Nếu vẫn xung đột, ghi rõ vị trí và xin chốt trước khi duyệt tuyến. Khi dây, via hoặc polygon đã có làm tuyến đi vòng, thêm góc hoặc thêm via, áp dụng [ưu tiên tối ưu và phép kiểm E08e](#e08e). | Trên từng lớp, rà các đoạn giữa hai pad, via hoặc điểm rẽ. Thử kéo thẳng và gộp các đoạn chéo 45° cùng hướng bị ngăn bởi một đoạn lệch trục ngắn. Sau khi đổ lại đồng, kiểm điểm rẽ, vai pad/via, bề rộng, khoảng hở và đường hồi. Với cặp vi sai hoặc tín hiệu có ràng buộc chiều dài, kiểm thêm ghép cặp, trở kháng và độ lệch chiều dài. So sánh đường tâm, số góc bẻ và số lần đổi lớp của tuyến hiện tại với phương án rút gọn. Kiểm tra các nhánh tải, đường hồi, vật cản và yêu cầu phối hợp chiều dài trên cả tuyến trước khi giữ một đoạn đi vòng. Đếm via mang tín hiệu dọc đường thực giữa hai chân. Với net phân nhánh, kiểm từng đường từ nguồn phát đến chân nhận, kể cả đoạn chung. Thống kê riêng via GND và via phân phối nguồn. |

### E08e

**Tối ưu cả tuyến cũ, tuyến mới và vùng đồng liên quan**

1. Trước khi chấp nhận đi vòng hoặc thêm via, phải so sánh hai phương án trên bản sao layout. Ở phương án đầu, giữ tuyến đang chắn và tìm lối cho tuyến mới. Ở phương án thứ hai, thử đi lại dây, dời via hoặc sửa biên polygon liên quan để mở lối. Áp dụng phép so sánh này cả khi rà một tuyến đã đi xong mà vẫn còn đường vòng, góc bẻ hoặc via có thể bỏ. Nếu đoạn đó buộc phải giữ nguyên, ghi rõ ràng buộc điện hoặc cơ khí, hoặc vị trí cố định đã chốt.
2. So sánh chiều dài, số góc bẻ và số via của từng tuyến bị ảnh hưởng. Đếm via trên cả đường từ chân phát tới từng chân nhận, gồm các đoạn chung và các đoạn đổi tên net qua linh kiện nối tiếp. Thực hiện phương án giảm được đoạn vòng, góc bẻ hoặc via sau khi xét hiệu quả trên tất cả các tuyến liên quan. Mỗi tuyến phải đạt giới hạn riêng và có đường hồi phù hợp theo E03. Khi tác động tới cặp vi sai, kiểm cả hai dây theo E12. Nếu vẫn phải đi vòng hoặc đổi lớp, ghi lại ràng buộc và kết quả so sánh tại vị trí đó.
3. Sau khi đi lại, đổ đồng và lần các nhánh cùng net trên mọi lớp liên quan. Nếu hai nhánh tách ra rồi nhập lại cùng hai điểm, xác định chức năng của từng nhánh. Loại phần đồng và via dư khi không có chức năng điện chủ đích. Kiểm lại các chân tải, khoảng hở, đường hồi và DRC trên cả vùng đã thay đổi. Nếu dời via hoặc sửa polygon, kiểm tiếp xúc đồng ở từng lớp liên quan sau khi đổ lại. Với vùng nguồn, kiểm thêm cổ đồng hẹp nhất, cụm via chia dòng, khả năng tải và thứ tự cấp tới tải.

## Chân đặc biệt và giao tiếp

| Mã | Quy tắc | Cách kiểm tra |
|---|---|---|
| E09 | Với chân đầu ra của bộ ổn áp nội trong IC, dùng đúng tụ, tải và kiểu kết nối mà datasheet cho phép. Giữ riêng đường nguồn nội khi linh kiện yêu cầu. | Kiểm tra đường từ chân ra tới tụ và từng nhánh tải, kể cả đường có thể nối sang nguồn ngoài hoặc tạo vòng thừa. |
| E10 | Định cỡ đường đồng và via theo dòng thực của từng nhánh. Xác định riêng dòng đầu vào, dòng sau chuyển đổi và dòng qua tải. | Ghi giả thiết dòng, thời gian mang tải và cấu trúc lớp đồng dùng để chọn tiết diện. |
| E12 | Với cặp vi sai, đi hai dây cùng hành lang qua đúng các linh kiện của mạch tham chiếu. Ưu tiên cùng lớp, ít lần đổi hướng và giữ lớp tham chiếu liên tục. Chọn bề rộng, khe cặp, khoảng cách tới tín hiệu khác và giới hạn lệch chiều dài theo giao tiếp, stackup và yêu cầu nhà sản xuất. | Đối chiếu cực tính và thứ tự chân. Đo chiều dài, độ lệch, khe cặp, khoảng cách tới cặp khác và số via trên đồng thực. Xác minh trở kháng theo stackup đã chọn. |
| E13 | Với cổng có biến áp cách ly, xác định ranh giới cách ly, vùng cấm đồng, cách nối vỏ và mặt tham chiếu theo thiết kế giao tiếp. Phía IC giữ đường hồi liên tục, đặt tụ và nguồn xung nhịp gần chân theo mạch tham chiếu. | Kiểm từng lớp dưới đầu nối và biến áp, cách tách mass vỏ với mass mạch, đường hồi phía IC và thứ tự cấp nguồn qua bộ lọc. |

## Cơ khí, bố trí và chữ in

| Mã | Quy tắc | Cách kiểm tra |
|---|---|---|
| M01 | Chốt biên bo, phần nhô, vị trí gá, số lớp và mặt lắp trước khi xếp linh kiện. Khi chọn lắp một mặt, bố trí toàn bộ linh kiện thuộc phương án đó trên mặt đã chọn. | Đối chiếu đường bao, phần gá, stackup và mặt lắp với phiên bản cơ khí đang có hiệu lực. |
| M02 | Giữ vị trí, hướng cắm/nhấn và mặt chuẩn cơ khí của cổng, công tắc theo bản vẽ lắp. Chừa khoảng thao tác cho đầu cáp và module theo hướng cắm, rút. | Đo từ mặt tiếp xúc hoặc mặt bích được chỉ định tới mép bo và kiểm tra thao tác khi bo đã lắp trong vỏ. |
| M03 | Chọn đường kính và tâm lỗ bắt vít theo vít, trụ và mặt chuẩn của cụm lắp. Ghi rõ kích thước nào mới là giả thiết. | Đối chiếu khoảng cách giữa tâm lỗ, khoảng cách tới mép bo và vùng tránh cho đầu vít. |
| M05 | Xếp theo khối chức năng, chừa lối đi dây và khoảng thao tác. Giữ vị trí tương đối đã chốt cho các linh kiện nhạy với bố trí, ghi rõ hướng nhìn khi mô tả trước/sau. | Sau khi xếp lại, kiểm tra kích thước thân, chiều cao, trụ vít, hành trình cắm/rút và vị trí tương đối của các linh kiện này. |
| M07 | Chữ in phải đọc được mã linh kiện, tên cổng, chân đầu và cực tính. Khung schematic phải vừa nội dung. | Rà chữ đè pad, chữ chồng nhau, chữ bị cắt ở mép bo hoặc ở khung sơ đồ. |
| M08 | Bổ sung model 3D cho các linh kiện thực sự lắp, ưu tiên kiểm các chi tiết có ảnh hưởng cơ khí. Ghi rõ model theo mã hãng và model minh họa. | Đối chiếu danh sách lắp với hình 3D. Lấy kích thước dùng để chốt lắp ráp từ bản vẽ có căn cứ. |

## Linh kiện và lắp ráp

| Mã | Quy tắc | Cách kiểm tra |
|---|---|---|
| C01 | Ánh xạ symbol và footprint theo chức năng chân, số chân và hướng nhìn trong bản vẽ package, kể cả tab hoặc pad tản nhiệt. | Đối chiếu từng chân giữa datasheet, symbol và pad footprint. |
| C02 | Khi chọn hoặc thay một mã trong BOM, đối chiếu thông số điện, kiểu chân, bước chân, kích thước và chiều cao với tài liệu đúng biến thể. Với đầu cắm, đối chiếu thêm bộ phận ghép nối thực tế. | So mã mua với footprint và khoảng trống lắp ráp. Liệt kê từng vị trí còn thiếu thông số. |
| C03 | Chọn đầu nối theo số cực, bước chân, hướng cắm, cách lắp, kiểu tiếp điểm và pinout của thiết bị kết nối. | Đối chiếu pad đầu tiên, chiều đánh số và hướng tiếp xúc của cáp hoặc đầu ghép ở cả hai đầu. |
| C05 | Với cảm biến ngoài bo, xác định pinout cáp, dạng tín hiệu về bộ xử lý và tốc độ làm việc theo ứng dụng. Với cảm biến quang, xác định thêm cách bố trí phần phát và phần thu. | Lần từng chân từ đầu nối qua mạch xử lý tín hiệu và đối chiếu mức ra với chân nhận. |
| C06 | Khi dự kiến thay biến trở bằng điện trở dán sau khi tinh chỉnh, chừa hai điện trở cho cầu phân áp hoặc một điện trở cho cấu hình biến trở hai cực. Chọn kiểu chỉnh phù hợp khoảng trống lắp ráp. | Ghi rõ các phương án lắp và linh kiện để trống để người lắp chọn đúng cấu hình. |
| C07 | Chọn driver, số bộ mở rộng I/O và giao tiếp theo chức năng cùng số chân cần dùng. Với chân địa chỉ phần cứng, đặt mức logic xác định theo datasheet và phương án kéo đã chọn. | Đối chiếu sơ đồ chân, mức địa chỉ, giao tiếp điều khiển và ánh xạ tín hiệu tới bộ xử lý. |

## Kiểm tra và bàn giao

| Mã | Quy tắc | Cách kiểm tra |
|---|---|---|
| V01 | Chọn công cụ và skill KiCad phù hợp cho placement, routing và kiểm tra. Đối chiếu datasheet khi thay linh kiện hoặc xác định hành vi điện. | Kết hợp kết quả công cụ với việc lần nguyên lý và đường dòng. |
| V02 | Sau khi sửa layout, đổ lại đồng, chạy DRC KiCad và kiểm tra net/pin. Khi liên quan, đối chiếu schematic với PCB. | Đọc cả lỗi lẫn cảnh báo. Xem đồng từng lớp, chữ in, courtyard và thân 3D ở khu vực bị ảnh hưởng. |
| V03 | Giữ các giới hạn thiết kế và footprint đã xác nhận khi xử lý lỗi. | Báo rõ lỗi cũ, lỗi mới, kết nối chưa đi và các điểm còn chờ xác minh trước khi sản xuất. |
| V04 | Sửa trên bản sao và sao lưu trước khi cập nhật bản chính. Bảo vệ các thay đổi đang mở trong trình biên tập. | Đối chiếu phiên bản giữa PCB chính, ảnh duyệt, báo cáo, bản khôi phục và gói bàn giao. |
| V05 | Gắn mỗi kết luận đã sửa hoặc đã kiểm tra với file và kết quả tương ứng. | Ghi rõ phạm vi kiểm tra hình học, tính toán điện/nhiệt, đo tín hiệu và thử cơ khí thực tế. |
| V06 | Với mỗi lỗi được chỉ ra, rà các vị trí tương tự trong phạm vi được giao. Khi chốt cách xử lý, lưu điều kiện áp dụng và phương pháp kiểm tra thành quy tắc dùng lại. | Lưu mã linh kiện, net, vị trí, trị số và hình đối chiếu trong quyết định riêng của từng bo. |
