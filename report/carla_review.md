# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Đêm, trời xám đậm, đường hai chiều vạch vàng đôi, sau là khối nhà gạch đỏ. Buýt quay ngang chiếm khoảng 60% bề ngang ảnh, người mặc đồ kaki đứng giữa hai bánh, không bị gì che. Có vài mảng ướt mờ bên trái nhưng không thấy hạt mưa. Đúng S-01 về buýt và người; không thấy xe con phía trước hay xe chạy tự do. Bóng dưới thân xe rất nhạt nên bánh trông hơi nổi.
- Nhận xét nhãn: Box person #3 (42×128) sát, mask kín cả bàn tay. Box bus #1 nới phải đến gương chiếu hậu (x≈803) nên góc phải có nhiều nền; giữ vì gương là phần nhìn thấy. 11 car và 3 person trong JSON có box null, cần lọc khi xuất. Không thấy vật nào thiếu nhãn.
- Cần cải thiện kịch bản: Thêm 1–2 xe con ở làn trái (đang trống hoàn toàn); tăng mưa 42→70 để thấy hạt mưa; thêm frame người ở ngay đầu xe để bị che một phần.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Buýt leo lên dải phân cách, bánh sau nằm trên vỉa và tán cây che nóc, gốc cây lộ ra dưới gầm cạnh bánh: giống xe đâm xuyên cây, không hợp lý. Mặt đường ướt, phản chiếu đèn khá rõ. Người ở ngay bánh trước, viền hơi nhòe (vệt ghost) và chìm vào nền xe. Đúng S-01 về đêm ướt, sai về vị trí xe.
- Nhận xét nhãn: Bus vis 0,94: mask đã khoét đúng phần lá che, nhưng còn bám một số mảng giữa các kẽ lá, viền răng cưa. Person #3 (48×145) sát dù ảnh nhòe. Hai lớp đều nên giữ. 29 car và 10 person có box null, không cái nào thấy trong ảnh.
- Cần cải thiện kịch bản: Chỉ spawn buýt trên lane Driving và kiểm tra va chạm với cây, dải phân cách; chạy thêm vài tick trước khi chụp hoặc tắt motion blur/TAA để hết ghost.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Giao lộ rộng có cột đèn tín hiệu hai bên, vạch vàng đôi. Nền xa sáng hơn nên buýt tách nền rõ. Người kaki đứng sát sau bánh sau, màu nhợt và nhòe, gần hòa vào thân xe trắng. Đường gần như khô, có vài vệt dọc rất mờ. Không có xe nào khác dù giao lộ lớn.
- Nhận xét nhãn: Person #3 (40×120) sát. Bus vis 0,987, box kéo phải tới gương ở x≈702. Đèn giao thông không thuộc 3 lớp nên không có nhãn là đúng. Không thiếu nhãn. 5 car null.
- Cần cải thiện kịch bản: Đặt 3–5 xe chờ đèn ở giao lộ; đổi áo người đi bộ sang màu tối hoặc áo mưa để có cả ca dễ lẫn lẫn ca tương phản cao.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Đuôi buýt nằm trên vỉa hè, bị thân cây bên trái và tán lá che. Người cũng đứng trên vỉa, đầu tối chìm vào mảng đen logo CARLA: ca khó nhận diện. Bên phải có xe con đỏ sẫm trong vùng tối. Mật độ khá hơn đa số ảnh, có phản chiếu đèn trên đường.
- Nhận xét nhãn: Car #16 (129×39, vis 1,0) box và mask sát, nên giữ. Bus vis 0,93, mép trái cắt đúng theo thân cây. Person #3 (44×123) sát dù mắt thường khó thấy đầu; giữ. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Đưa buýt về lòng đường; giữ bố cục cây che vì có ích nhưng thêm đèn pha cho ego để thấy đầu người, kèm biến thể không đèn pha.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Buýt rất gần và rất to: box cao 316 px, rộng 713 px, bị phối cảnh kéo nghiêng. Bánh sau như lơ lửng trên mặt đường. Người giữa xe thấy rõ. Cạnh mũi xe bên phải là chậu hoa và một khối đỏ ở xa (giống ki-ốt), dễ nhầm với xe. Có ánh đỏ dưới gầm là đèn hậu của xe con bị che.
- Nhận xét nhãn: Car #4 chỉ 77×5 px, vis 0,012, lộ qua khe gầm: nên lọc. Bus #1 sát, box lấy cả gương. Person #3 (46×156) sát. Khối đỏ bên phải không có nhãn, hợp lý nếu là công trình.
- Cần cải thiện kịch bản: Tăng khoảng cách thêm vài mét cho frame này; đặt xe con lệch làn để lộ ít nhất 30% thay vì chỉ thấy gầm.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Ngã rẽ tối, nền tường rào và nhà mái ngói. Buýt nằm ngang gần chuẩn, người bước giữa xe, chân có bóng đổ hướng trái. Đường khô, vạch trắng đứt rõ, không thấy dấu hiệu mưa. Không có xe khác.
- Nhận xét nhãn: Person #3 (44×138) và bus #1 (vis 0,985) đều sát. Góc phải box bus nhiều nền do gương. Dải hàng rào phía sau không bị lẫn vào mask. 8 car, 2 person null.
- Cần cải thiện kịch bản: Tăng wetness/độ đọng nước (ví dụ wetness 80, deposits 60) vì ảnh hiện đọc như đêm khô; thêm người thứ hai đi ngược chiều.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Buýt lấn bánh sau lên bó vỉa. Bên trái có xe con xanh đậm trên phần vỉa/đường khác, bị cắt mép ảnh. Dưới gầm buýt lộ đèn và biển số xe con phía sau, hắt ánh đỏ xuống đường ướt. Đây là một trong ít ảnh có đủ ba lớp.
- Nhận xét nhãn: Car #12 (207×71, vis 0,935, chạm mép trái) sát, giữ và nên gắn truncated. Car #7 chỉ lộ 82×18 px, vis 0,18 dưới gầm: nên lọc hoặc đặt ignore. Person #3 (38×119) sát; tay người và xe con dưới gầm không bị trộn mask.
- Cần cải thiện kịch bản: Giữ kiểu có xe hai bên; dời xe con #7 sang trái 2 m để thấy đuôi xe thay vì chỉ thấy gầm.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Trong hầm, tường gạch trắng sáng chói bên phải, cột bê tông nâu bên trái. Đường bóng ướt, phản chiếu sọc xanh của buýt rất rõ, nhưng trong hầm thì không thể thấy mưa. Người ở gần đuôi xe, nổi rõ. Có quầng đỏ đèn hậu xe bị che.
- Nhận xét nhãn: Car #2 chỉ 38×9 px, vis 0,031: lọc. Person #3 (49×138) sát, box nằm chồng lên box bus và car #2 nhưng mask tách đúng. Bus vis 0,986, mép cột bê tông cắt gọn.
- Cần cải thiện kịch bản: Tách cảnh hầm thành kịch bản riêng hoặc loại khỏi S-01; nếu giữ thì cân exposure để tường phải không cháy sáng.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Nền nhà trắng có nhiều cục nóng điều hòa lặp lại. Buýt gần, lệch trái, bánh sau có vẻ không chạm đất. Người đi ở khoảng giữa hai bánh, chân nằm trên vạch làn trắng. Đường khô, không có hạt mưa, không có xe con.
- Nhận xét nhãn: Person #3 (43×133) sát; bàn chân sát vạch trắng vẫn tách đúng. Bus #1 (614×275) sát thân, phần phải là gương. Vật nhìn qua kính (nhà phía sau) được tính vào mask bus, là quy ước chung của mask toàn xe. Không thiếu nhãn.
- Cần cải thiện kịch bản: Hạ buýt đúng cao độ mặt đường (snap theo waypoint và bật physics); thay nền khu dân cư bằng phố có hàng quán.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Đường cong vùng ngoại ô, cỏ và cây bên phải. Ảnh tối, người mặc kaki đứng trước bánh sau tối màu, đầu trùng mảng đen nên khó thấy. Bánh trước gần như đè lên lề cỏ. Mặt đường có vá nhựa lộ ô vuông, trông như lỗi texture.
- Nhận xét nhãn: Person #3 (45×129) vis 1,0: nhãn đúng dù tương phản thấp; nên giữ làm ca khó. Bus vis 0,98, mask sát cả lốp. 1 car và 2 person null. Không thiếu nhãn.
- Cần cải thiện kịch bản: Thêm ánh đèn pha ego hướng vào người; sửa vị trí buýt để không đè lề ở đoạn cong; đổi texture đường.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Phố có tường gạch, cây lá vàng và cột đèn bên phải. Buýt ngang đường, hơi xa hơn, vạch vàng hai bên trái. Người giữa xe thấy trọn từ đầu tới chân. Đường có vài vùng bóng nhẹ; trời âm u nhưng không thấy mưa. Lá mùa thu không hợp bối cảnh Việt Nam.
- Nhận xét nhãn: Person #3 38×115 là một trong các box nhỏ, vẫn sát. Bus vis 0,989. Không có lá hay cột che bus nên biên mask sạch. Chỉ 1 car null, tức mật độ quanh đây rất thấp.
- Cần cải thiện kịch bản: Spawn traffic quanh ego (bán kính 50 m) thay vì rải đều bản đồ; thêm người trên vỉa hè phải đang trống.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Buýt rất gần, chiếm từ x≈46 đến 726, che gần hết phố sau. Người đứng ngay trước bánh sau, đầu trùng mảng đen logo. Đường hai chiều hơi bóng, có vệt dọc mờ khó xác định là mưa. Không có xe khác dù JSON ghi 21 car, 13 person (đều null).
- Nhận xét nhãn: Person #3 (52×146) sát, mask không dính vào lốp. Bus #1 sát (vis 0,978). Lượng object null cao cho thấy phải lọc theo bbox khác null trước khi đếm mật độ. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Đặt buýt xa hơn hoặc lệch ngang để lộ ít nhất một phần phố phía sau; dịch người sang mũi xe.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Đường cạnh tường đá, có quầng sáng trắng tròn cháy sáng trên tường như đèn pha chiếu thẳng: trông không thật. Buýt xa hơn (cao 216 px, thấp nhất lô), bánh lơ lửng trên đường. Bên trái lấp ló đèn xe con sau đuôi buýt. Đèn đường có quầng sương, hợp fog 12.
- Nhận xét nhãn: Car #17 chỉ lộ 23×29 px, vis 0,265: ca ranh giới, giữ với cờ occluded hoặc ignore vì người xem cũng khó nhận. Car #2 80×6 px, vis 0,028: lọc. Person #3 (36×113) sát.
- Cần cải thiện kịch bản: Giảm cường độ đèn pha của xe bị che để hết cháy sáng; dời car #17 sang trái 1–2 m để vis lên trên 0,5.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Tường đá có ba đèn rọi, vạch làn đứt rõ. Xe con đỏ bên phải bị cắt ở mép ảnh, buýt ngang đường, người đứng giữa hai bánh. Chân người có mảng sáng bên dưới và bóng không khớp hướng đèn, trông như đứng hơi nổi. Mép phải còn một vật tròn cắt nửa.
- Nhận xét nhãn: Car #14 (181×59, vis 0,97) sát, chạm mép ảnh nên cần cờ truncated. Person #3 (48×140) sát nhưng không lấy bóng, đúng. Bus vis 0,987. Vật tròn ở mép phải không giống lớp nào, không gán là hợp lý.
- Cần cải thiện kịch bản: Giữ xe con đỏ, thêm xe thứ hai ở làn trái; chỉnh cao độ spawn người để chân chạm đất.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Bánh sau buýt nằm trên dải phân cách, sau là tường đá dài. Cùng khu vực với ảnh 02 nên nền lặp. Người ở sát bánh trước gần đầu xe, là vị trí hợp lý nhất để gợi ca bị che, nhưng vẫn thấy trọn thân. Không có xe con dù JSON có 30 car null.
- Nhận xét nhãn: Person #3 (38×122) sát, phần lưng trùng lốp vẫn tách đúng. Bus vis 0,981, trụ dưới gầm (gần bánh sau) không bị gộp vào mask. Không thiếu nhãn.
- Cần cải thiện kịch bản: Đổi điểm spawn để không trùng phố với ảnh 02; kéo người sang bên kia mũi xe để vis còn 0,3–0,7.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Ảnh đa dạng nhất về người: ngoài người kaki còn một phụ nữ áo xanh đứng lề phải gần camera. Áo ba lỗ giữa đêm mưa, đứng im tư thế cứng, không hợp thời tiết. Buýt đè vạch và vỉa phải, nền hàng rào cây và ghế đá. Vũng phản chiếu dưới gầm khá rõ.
- Nhận xét nhãn: Person #7 (53×187, vis 1,0) box sát, giữ. Box bus có mép phải (gương) lấn vào box #7 một chút, mask không trộn. Person #3 (48×145) sát. Thùng rác, ghế không bị gán nhầm.
- Cần cải thiện kịch bản: Giữ cấu hình 2 người nhưng dùng blueprint có áo khoác/ô; đưa buýt về giữa làn; thêm animation đi cho người lề đường.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Đường lớn vạch vàng đôi, tường gạch phải, khung thép cầu phía sau trái. Buýt gần, nghiêng phối cảnh mạnh, bánh sau trông lơ lửng. Người ở gần đuôi xe, thấy rõ nhờ nền thân trắng. Mặt đường trái ướt bóng, không thấy hạt mưa. Không xe khác.
- Nhận xét nhãn: Person #3 (53×148) sát. Bus 656×298, vis 0,984, box sát thân và gương. Chỉ 1 car null và 0 person null: cảnh thật sự vắng chứ không phải bị che.
- Cần cải thiện kịch bản: Tăng số người từ 1 lên 3–4 ở vị trí khác nhau; thêm xe máy hoặc ô tô ngược chiều ở làn trái.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Phố dân cư, hàng rào và cây phải, mũi tên rẽ trên đường. Buýt gần, chiếm khoảng 75% bề ngang ảnh. Người giữa xe to rõ. Có hai đốm phản chiếu đèn gần camera, mặt đường ướt tốt hơn nhiều ảnh khác. Bánh sau gác mép lề trái.
- Nhận xét nhãn: Person #3 (52×163) sát, là một trong các box người lớn nhất. Bus 726×292, vis 0,986, sát. Cả 14 car và 12 person còn lại đều null: buýt và hai bên lề che hết hoặc nằm ngoài khung. Không thiếu nhãn.
- Cần cải thiện kịch bản: Giữ mức ướt; đổi kích cỡ/khoảng cách buýt sang 14–16 m để lộ vài trong số các xe, người đang bị che hết.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Giao lộ có đèn đỏ, dãy nhà cổ có đèn vàng bên trái. Bố cục rõ, buýt ngang ngay sau vạch dừng. Người nhìn nghiêng, chân khép nên rất mảnh. Có vũng nước tối bên phải. Giao lộ lại không có xe chờ đèn hay người khác.
- Nhận xét nhãn: Person #3 chỉ rộng 27 px (27×126), mảnh nhất lô; box vẫn sát, giữ. Bus vis 0,988. Đèn xanh/đỏ nhìn qua kính nằm trong mask bus theo quy ước. Không thiếu nhãn.
- Cần cải thiện kịch bản: Thêm hàng xe dừng đèn đỏ và người trên vạch sang đường; thêm tư thế bước rộng, chạy.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Dưới cầu cạn, dầm thép sáng vàng phía trên. Buýt che mũi vào trụ cầu phải (khoảng cách rất sát, có thể chạm). Người gần bánh trước, vùng thân dưới trùng lốp và bóng. Đường bóng nhẹ. Dưới cầu không có mưa trực tiếp nên không kiểm tra được mưa 42.
- Nhận xét nhãn: Person #3 (41×128) sát. Bus vis 0,986, gương nằm trước trụ cầu vẫn được lấy đúng. Không có car nào lộ; 9 car và 5 person null. Không thiếu nhãn.
- Cần cải thiện kịch bản: Đặt tránh trụ cầu; nếu muốn có cảnh dưới cầu thì thêm xe đi từ sau trụ ra và ghi tag "under_bridge".

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Giao lộ cạnh cầu thép, xe con xanh đậm bật đèn pha ló ra sau đuôi buýt, vệt sáng trên đường khá thật. Người ở đuôi buýt, rõ. Đây là ảnh tốt về tương tác nhiều xe: có xe bị buýt che một phần. Mưa vẫn không thấy.
- Nhận xét nhãn: Car #4 (129×77, vis 0,58) sát phần nhìn thấy, giữ làm ca che khuất. Car #2 6×2 px, 9 pixel, vis 0,001: phải lọc. Person #3 (54×154) sát. Mép trái mask bus có mẩu viền răng cưa nhỏ, lệch 1–2 px ngoài thân.
- Cần cải thiện kịch bản: Lấy cấu hình này làm mẫu; thêm biến thể người đứng giữa xe con và buýt, vis 0,3–0,6.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Hầm, trụ bê tông đen lớn che đuôi buýt. Nửa trái tối đặc và nhiễu hạt, nửa phải cháy sáng trên tường gạch. Người gần bánh trước, tương phản vừa. Có che khuất bởi hạ tầng tốt nhưng không có mưa trong hầm.
- Nhận xét nhãn: Bus vis 0,86, box cắt đúng ở mép trụ (bắt đầu x=230). Cạnh chéo của chân trụ được mask theo đúng. Person #3 (44×137) sát. 14 car null. Không thiếu nhãn trong vùng nhìn được; nửa trái quá tối để xác nhận bằng mắt.
- Cần cải thiện kịch bản: Tăng sáng hầm trái hoặc dùng exposure thủ công; chuyển che khuất từ buýt sang người (người ló sau trụ).

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Cảnh sáng nhất lô, gần như đèn studio, nhà gạch đỏ và cầu thép phía sau. Đọc không giống "chập tối mưa". Buýt gác bánh trước lên vỉa phải. Người giữa xe rõ, chân có phản chiếu mờ trên nền ướt. Không có xe khác.
- Nhận xét nhãn: Person #3 (49×153) và bus #1 (683×282, vis 0,984) đều sát. Cảnh đủ sáng để kiểm: không có vật nào thấy mà thiếu nhãn. Chỉ 1 car null.
- Cần cải thiện kịch bản: Giảm cường độ đèn đường/exposure để phù hợp mặt trời −8°; đặt buýt không lên vỉa; tăng xe quanh ego.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Ca khó nhất: trong hầm tối, trụ bê tông che giữa thân buýt, còn người đứng phía trước trụ nhưng tối đến mức gần như vô hình. Buýt chỉ thấy hai mảnh trái và phải. Mất khả năng kiểm tra bằng mắt, không có mưa và không có xe con.
- Nhận xét nhãn: Bus vis 0,66, mask tách hai mảnh, một box bao cả hai (109–737) gồm cả trụ: đúng theo quy ước một vật một box nhưng nhiều nền. Person #3 vis 1,0 (53×150) về hình học đúng, song visibility không đo độ sáng: nên giữ với tag low_light, không dùng để đánh giá mà không tăng sáng.
- Cần cải thiện kịch bản: Bật đèn pha ego, tăng ánh sáng hầm; tạo cặp ảnh cùng cảnh có/không đèn pha. Thêm chỉ số tương phản để lọc ngoài visibility.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Giao lộ rất tối, có vạch sang đường rõ nhất lô, nhưng người lại đi sau vạch thay vì trên vạch. Xe con đỏ ló nửa thân sau mũi buýt. Có ánh đèn hậu đỏ dưới gầm. Người tối, lẫn vào thân xe. Không thấy mưa.
- Nhận xét nhãn: Car #6 (57×36, vis 0,457) đúng phần thấy, giữ và cờ occluded. Car #2 3×3 px, 7 pixel: phải lọc. Person #3 33×117 sát dù tối; giữ. Bus vis 0,987, gương sát.
- Cần cải thiện kịch bản: Đặt đường đi của người trên vạch sang đường; bật đèn pha ego; kéo xe con đỏ ra thêm 1 m.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dưới gầm cầu thép sáng vàng, đường mở sâu bên trái. Buýt to và sáng, bánh sau có vẻ lơ lửng. Người giữa xe, rõ. Rất xa bên trái có đốm đỏ là xe con chỉ vài pixel. Đường bóng nhưng không có mưa.
- Nhận xét nhãn: Car #4 chỉ 9×4 px (27 pixel) dù vis 1,0: ví dụ cho thấy chỉ lọc theo visibility là không đủ, cần ngưỡng kích thước 20×20 px; lọc. Bus #1 và person #3 (48×146) sát.
- Cần cải thiện kịch bản: Đặt xe con ở 25–40 m thay vì tận cuối đường; thêm người đi trên vỉa trái đang trống.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Cực tối, tường đen lớn che toàn bộ bên trái và đuôi buýt. Người đứng sát mép tường, trước lốp đen, gần như chỉ thấy mảng chân nhờ phản chiếu. Ánh đèn trên đường ướt đẹp. Bên phải tường có quầng sáng cháy. Ảnh đúng tinh thần "hiểm" nhưng thiếu sáng quá mức.
- Nhận xét nhãn: Bus vis 0,80, box bắt đầu đúng mép tường (x=342). Person #3 (29×131, vis 1,0): mắt thường chỉ thấy chân và mép người, nhãn lấy từ mask mô phỏng nên vẫn trọn thân; giữ nhưng tag low_light. Không xác nhận được có thiếu nhãn ở vùng đen.
- Cần cải thiện kịch bản: Thêm đèn pha ego; nếu mục tiêu là người ló sau tường thì dời người sang trái để vis 0,3–0,7.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Phố rộng có nhà cao tầng bên phải. Có hai người: người kaki ngay đầu buýt và một người áo ca-rô đi lề phải phía xa. Đây là vị trí người chính hợp với "đi qua mũi xe" nhất. Đường hơi bóng, không thấy mưa, không có xe con. Phía trái xa có mái che nhỏ vàng giống trạm chờ.
- Nhận xét nhãn: Person #29 (40×92, vis 0,999) sát, giữ; là ví dụ người ở khoảng cách khác. Person #3 (53×152) sát, phần sát đầu xe tách mask đúng. Bus vis 0,98. Mái che vàng bên trái không bị gán nhầm thành xe.
- Cần cải thiện kịch bản: Giữ, thêm 3–4 frame liên tiếp người đi từ khuất sau mũi xe ra tới vị trí này; thêm xe ngược chiều.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Giao lộ có đèn tín hiệu, thùng rác xanh/cam ở xa bên phải. Người ở sau bánh sau, áo nhòe nhẹ vào thân xe. Đường khô, hơi bóng; có ánh đỏ dưới gầm nhưng không lộ xe con. Nền tối, nhiều khoảng trống, chỉ một người một buýt.
- Nhận xét nhãn: Person #3 (40×131) sát, mép người nhòe vẫn bao đủ. Bus vis 0,982, gương ngay trước cột đèn vẫn được tách. Thùng rác không thuộc lớp. 8 car null dù thấy ánh đèn đỏ: đúng quy tắc không gán vật chỉ thấy ánh sáng.
- Cần cải thiện kịch bản: Giảm TAA/motion blur; cho xe con phía sau lệch làn để thấy; thêm mưa và vũng nước.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Cùng kiểu tường đá và quầng sáng tròn trắng như ảnh 13, nền lặp lại rõ. Buýt ngang đường, bánh trước sát vỉa phải. Người ở gần bánh trước, dáng rõ. Lộ một phần lốp và gầm của xe con phía sau buýt. Đèn đường có sương nhẹ, không thấy hạt mưa.
- Nhận xét nhãn: Car #2 (81×11 px, vis 0,094) chỉ lộ dải gầm: lọc. Person #3 (38×117) sát. Bus vis 0,985, mask không dính vùng sáng trắng. 25 car và 9 person null.
- Cần cải thiện kịch bản: Loại bớt frame trùng tuyến tường đá này; chuyển sang Town khác hoặc chọn waypoint cách nhau ít nhất 80 m; giảm đèn cháy sáng.

## Tổng kết cả lô

Số liệu đếm từ `labels_carla/objects.json` (30 ảnh): 30 box bus, 32 box person, 14 box car; 20/30 ảnh không có box car nào. Chỉ 2 ảnh có người thứ hai (ảnh 16 và 28).

- 3 vấn đề lặp lại nhiều nhất:
  1. **Thiếu đúng ca nguy hiểm cần huấn luyện.** Person #3 có visibility ≥ 0,999 ở cả 30 ảnh: người luôn đứng giữa camera và buýt nên không bao giờ bị buýt che. Người khuất sau buýt thì khuất hoàn toàn (box null), không có trạng thái trung gian. Người chính là cùng một mẫu đồ kaki, buýt luôn cùng một mẫu, cùng màu, cùng hướng mũi sang phải.
  2. **Thời tiết, ánh sáng và vị trí xe không đạt.** Gần như không ảnh nào thấy hạt mưa dù yêu cầu mưa 42; nhiều mặt đường đọc như khô; ảnh hầm và gầm cầu (08, 20, 22, 24, 26) không thể thể hiện mưa. Ánh sáng không ổn định: 24 và 27 gần như đen, 23 quá sáng. Buýt gác vỉa/dải phân cách (02, 04, 07, 15, 16, 23), bánh lơ lửng (05, 09, 13, 17, 26).
  3. **Mật độ thấp, nền lặp, nhãn vụn.** 8/14 box car nên lọc vì quá nhỏ hoặc chỉ lộ gầm: 05 #4, 07 #7, 08 #2, 13 #2, 21 #2, 25 #2, 26 #4, 30 #2. Các ảnh 02/15 và 13/30 lặp kiểu nền tường đá.
- Nhận xét chung về nhãn: box và mask sát vật, không thấy vật nào nhìn rõ mà thiếu nhãn. Visibility chỉ đo che khuất hình học, không đo độ tối (24, 27) và không đo kích thước (26 #4: vis 1,0 nhưng 9×4 px). Đề xuất lọc: bỏ box null; bỏ box có cạnh dưới 20 px; bỏ vis < 0,2; vis 0,2–0,5 giữ với cờ occluded; thêm tag low_light.
- Tình huống còn thiếu: người lộ 30–70% ở đầu hoặc đuôi buýt; trẻ em, người già, người che ô hoặc mặc áo mưa, nhóm nhiều người; xe máy và đường phố kiểu Việt Nam; buýt đỗ dọc lề (tự nhiên hơn buýt quay ngang); ban ngày, ngược sáng, sương dày; xe ngược chiều chói đèn pha; giao thông đông; ảnh không có buýt/người (âm bản).
- Đề xuất kịch bản cho lần chạy sau:

| Tham số | Hiện tại | Đề xuất |
|---|---|---|
| Mưa / độ ướt | 42 / không nêu | mưa 70–90, wetness 80–100, đọng nước 50–80; kèm nhánh mưa 0 |
| Sương | 12 | ba mức 10, 35, 60 |
| Mặt trời | −8° | −8°, 5° (ngược sáng), 45° (ban ngày) |
| Đèn pha ego | không nêu | 50% frame bật, exposure cố định |
| Buýt | một mẫu, quay ngang, 10–12 m | ít nhất 3 mẫu/màu, yaw 0–90° so với làn, cách 8–20 m, chỉ trên lane, bật physics để chạm đất |
| Người | một mẫu, vis 1,0 | ít nhất 10 blueprint gồm trẻ em; quỹ đạo từ sau buýt ra, 10 frame/lượt; mục tiêu 40% frame có vis 0,3–0,7 |
| Mật độ | tối đa 40 xe, 20 người rải trên bản đồ | spawn trong bán kính 50 m quanh ego, mỗi ảnh ít nhất 2 car lộ > 30% |
| Bản đồ / seed | Town03, 1729 | Town01, 03, 05, 10HD; ≥ 5 seed; waypoint cách nhau ≥ 80 m; loại hầm |
