"""Lời dẫn tiếng Việt cho reel array_multiplier.py.

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình xem mạch nhân mảng hai nhân hai, tiếng Anh gọi là array multiplier. "
     "Giống phép nhân đặt tính: lấy tích riêng phần, rồi cộng theo cột. Thử 11 nhân 11 nhị phân."),
    (7.15, "sim",
     "Bên trái là hai bit A, phía trên là hai bit B. Bốn cổng AND làm bốn tích riêng phần. "
     "Hàng dưới nhân với B0, hàng trên nhân với B1 — hàng này dịch một cột khi cộng. "
     "p0 đi thẳng ra từ A0 nhân B0. Half adder thứ nhất cộng cột kế, cho p1 và nhớ c1. "
     "Half adder thứ hai cộng A1 B1 với c1, cho p2 và p3."),
    (18.60, "ex_11",
     "Đặt A bằng 11, B bằng 11, tức ba nhân ba. Mọi công tắc đều bật. "
     "Cả bốn cổng AND đều cho ra 1. p0 sáng: A0 nhân B0 bằng 1. "
     "Cột kế: 1 cộng 1, half adder cho p1 tắt và nhớ c1 bằng 1 — giống 1 cộng 1 ở half adder. "
     "Half adder thứ hai nhận 1 và c1 bằng 1, cho p2 tắt, p3 sáng. "
     "Kết quả 1001 nhị phân, bằng 9. Đúng 3 nhân 3."),
    (98.22, "ex_01",
     "Đổi A thành 01, giữ B bằng 11: tức 1 nhân 3. A1 tắt nên hai cổng AND bên trái tối. "
     "p0 vẫn sáng. Cột kế: 0 cộng 1, p1 sáng, nhớ c1 tắt. "
     "A1 nhân B1 bằng 0, cộng c1 bằng 0, nên p2 và p3 đều tắt. "
     "Kết quả 0011 nhị phân, bằng 3. Đúng 1 nhân 3."),
    (165.95, "recap",
     "Tóm lại: bốn cổng AND tạo tích riêng phần, hai half adder cộng theo cột, giống nhân đặt tính. "
     "p0 bằng A0 B0. p1 và c1 từ half adder thứ nhất. p2 và p3 từ half adder thứ hai. "
     "11 nhân 11 bằng 1001, bằng 9. 01 nhân 11 bằng 0011, bằng 3."),
]
