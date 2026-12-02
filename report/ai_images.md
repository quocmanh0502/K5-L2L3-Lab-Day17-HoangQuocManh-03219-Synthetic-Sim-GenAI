# Ảnh sinh bằng AI

- Model / công cụ: `segmind/SSD-1B` (SDXL rút gọn, Apache 2.0, revision `60987f37e94cd59c36b1cba832b9f97b57395a10`), VAE `madebyollin/sdxl-vae-fp16-fix`, diffusers 0.30.3, chạy local trên GPU RTX 3050 Laptop 4 GB (CPU offload). Ảnh 1152×640, 28 bước, CFG 7.0, Euler ancestral. Script: [`scripts/generate_ai.py`](../scripts/generate_ai.py).
- Prompt (ghi các prompt đã dùng; 4 nhóm có 3 prompt, G5 thêm p4 và p5 vì p1–p3 cho cảnh quá dày đặc, thiếu xe buýt):
  - G1-p1: `dashcam photo, Vietnamese residential street, one small child stepping out from behind a parked city bus, wide road view, overcast day, realistic`
  - G1-p2: `dashcam photo, schoolboy with backpack walking onto the road in front of a parked bus, Vietnamese street, shop houses, realistic, sharp`
  - G1-p3: `realistic wide photo from a car windshield, Ho Chi Minh City street, large green bus parked at the right curb, a young girl running out from behind the bus`
  - G2-p1: `dashcam photo, Hanoi street at night, heavy rain, pedestrian crossing, wet road reflections`
  - G2-p2: `dashcam photo at night, pouring rain, a woman with an umbrella crossing the road ahead, cars with headlights, Hanoi shop signs, wet asphalt`
  - G2-p3: `dashcam photo, rainy night in Vietnam, two people in raincoats crossing the street in front of a bus, reflections, realistic`
  - G3-p1: `dashcam photo, narrow Vietnamese alley, parked cars, people walking, daytime`
  - G3-p2: `dashcam photo, narrow street in Hanoi old quarter, daylight, cars parked on both sides, several pedestrians walking, realistic`
  - G3-p3: `wide photo, Saigon narrow alley in the morning, a parked white car and a small van, a few people walking along the wall, documentary`
  - G4-p1: `dashcam photo, Vietnamese road in dense fog, bus and cars ahead, person on roadside`
  - G4-p2: `dashcam photo, foggy morning on a Vietnamese highway, one bus and one car ahead with red tail lights, a man walking on the shoulder`
  - G4-p3: `dashcam photo, strong low sun glare straight ahead, backlit Vietnamese street, silhouettes of pedestrians, cars and a bus`
  - G5-p1: `dashcam photo, crowded Vietnamese city street at rush hour, buses, cars, pedestrians`
  - G5-p2: `dashcam photo, evening rush hour traffic jam in Hanoi, rows of cars and one bus, people crossing between the cars, realistic`
  - G5-p3: `dashcam photo, rush hour in Ho Chi Minh City, a bus, cars and motorbikes, pedestrians on a crosswalk ahead, dusk`
  - G5-p4: `dashcam photo, eye level, following a big city bus in slow evening traffic in Hanoi, cars in both lanes, a few pedestrians crossing close ahead, realistic`
  - G5-p5: `dashcam photo from a car, stopped in traffic behind two cars next to a large red city bus, people walking across the street, Ho Chi Minh City, golden hour`
  - Negative prompt chung: `deformed, distorted limbs, extra limbs, fused people, warped wheels, duplicate, steering wheel, car interior, dashboard, text, watermark, timestamp, illustration, painting, 3d render, cartoon, close-up portrait`
- Số ảnh sinh ra: 57            Số ảnh giữ lại: 23 (loại 34)

| Nhóm | Sinh | Giữ | Lý do loại chính |
|---|---:|---:|---|
| G1 | 12 | 4 | buýt chồng hai tầng, ghép dính nhà/cây, góc nhìn ngang thay vì dashcam, không có buýt, người quá gần che đường |
| G2 | 11 | 5 | không có người băng rõ, người quá nhỏ, xe biến dạng, mặt nước phản chiếu phi lý |
| G3 | 9 | 5 | ngõ không có xe hoặc xe méo, người quá nhỏ |
| G4 | 9 | 5 | chỉ còn đốm đèn, không có vật nào gán được; người biến dạng |
| G5 | 16 | 4 | xe và người lặp thành hàng trăm khối dính nhau, góc nhìn từ trên cao, xe máy biến dạng |

<details><summary>Prompt và seed của từng ảnh giữ lại</summary>

| Ảnh | Prompt | Seed |
|---|---|---:|
| g1_01.png | G1-p1 | 20262201 |
| g1_02.png | G1-p1 | 20262202 |
| g1_03.png | G1-p1 | 20262203 |
| g1_04.png | G1-p2 | 20262301 |
| g2_01.png | G2-p1 | 20263203 |
| g2_02.png | G2-p2 | 20263302 |
| g2_03.png | G2-p2 | 20263303 |
| g2_04.png | G2-p3 | 20263402 |
| g2_05.png | G2-p3 | 20263403 |
| g3_01.png | G3-p1 | 20264201 |
| g3_02.png | G3-p1 | 20264202 |
| g3_03.png | G3-p2 | 20264301 |
| g3_04.png | G3-p2 | 20264302 |
| g3_05.png | G3-p2 | 20264303 |
| g4_01.png | G4-p1 | 20265202 |
| g4_02.png | G4-p2 | 20265302 |
| g4_03.png | G4-p2 | 20265303 |
| g4_04.png | G4-p3 | 20265402 |
| g4_05.png | G4-p3 | 20265403 |
| g5_01.png | G5-p4 | 20266503 |
| g5_02.png | G5-p4 | 20266504 |
| g5_03.png | G5-p5 | 20266602 |
| g5_04.png | G5-p5 | 20266603 |

</details>

- Gán nhãn: gán sơ bộ bằng YOLO11x chạy local (truck gộp vào `car`), sau đó rà từng ảnh phóng to 1,6 lần: xóa box giả và box trùng (ví dụ bụi cây ở g1_02 bị nhận thành người), sửa lớp (g4_02, g5_01), thêm 14 vật bị sót. Cờ `occluded` đặt khi box bị vật gần hơn đè trên 10% diện tích và cho ca bị cây/người che. Kết quả 200 box: 118 person, 68 car, 14 bus; 36 box occluded. Không gán xe máy, bóng phản chiếu, hành khách trong xe và đám đông mờ không tách được từng người. Xe buýt nhỏ/xe khách gán `bus`; van gán `car`. Ca chưa chắc chắn: g4_02 (xe thùng cao trong sương, chọn `bus`) và g4_05 (xe khách nhỏ ngược sáng, chọn `bus`).
- Lỗi thường gặp ở ảnh AI:
  - Đèn xe sai chiều hoặc sai loại: g2_03 nhìn như đuôi xe nhưng phát sáng như đèn pha; g2_02 cũng lẫn đèn trước/sau.
  - Chữ và biển số vô nghĩa (g2_04, g2_05, g3_05); biển hiệu thường thành chữ giống Hán thay vì tiếng Việt (g5_02).
  - Người ở xa dính nhau, mất chân hoặc thành bóng mờ (g1_04, g3_02, g5_04); g2_05 có áo mưa đỏ không rõ đầu.
  - Cấu tạo xe sai: buýt g1_04 có cửa và thân gãy khúc, buýt g2_05 có lưới tản nhiệt và cửa sổ méo.
  - Không theo hết prompt: g2_01 và g2_02 người đi dọc chứ không băng ngang; g4_01, g4_02 không có người; g4_04 không có xe; G3 hầu như không có xe máy. Trẻ ở G1 chủ yếu đứng giữa đường hoặc cạnh buýt, ít ảnh thực sự "ló ra" từ sau xe.
  - Thiên lệch phong cách: nón lá dày đặc ở ảnh ngược sáng, kiến trúc Đông Á chung chung, xe buýt kiểu cũ; rất ít xe máy so với Việt Nam thật.
- So với ảnh CARLA, ảnh AI hơn gì và kém gì:
  - Hơn: thấy rõ hạt mưa, đường ướt và phản chiếu đèn (cả G2), sương dày và ngược sáng (G4), điều mà lô CARLA không thể hiện được; bối cảnh, trang phục, loại xe, số người và độ tuổi đa dạng hơn; buýt đỗ ven đường hợp lý hơn buýt quay ngang, không có bánh lơ lửng.
  - Kém: không có ground truth nên phải gán tay (CARLA có sẵn box, mask, visibility chính xác); biên vật mờ ở xa làm box kém chắc chắn; không kiểm soát được khoảng cách, góc camera và vị trí người; hình học xe/người và phối cảnh không đảm bảo; không có chuỗi thời gian; có thiên lệch của model.
  - Cách dùng: CARLA cho hình học, che khuất có kiểm soát và nhãn; ảnh AI để bù thời tiết và bối cảnh. Không dùng ảnh AI để đánh giá an toàn; cần tập kiểm tra là ảnh thật.
