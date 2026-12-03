"""Lời dẫn tiếng Việt cho reel carry_lookahead.py.

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình xem bộ cộng tính trước nhớ, tiếng Anh gọi là carry lookahead. "
     "Cùng phép 11 cộng 6 như video trước, nhưng nhớ không lan từng bậc."),
    (10.27, "sim",
     "Mỗi cột có hai cổng: AND cho ra G, tức sinh nhớ, và XOR cho ra P, tức truyền nhớ. "
     "Bốn cột tính độc lập. Bên dưới là khối tính nhớ: mọi bit nhớ sẽ sáng cùng lúc. "
     "Hàng cuối là C4 và bốn bit tổng."),
    (27.18, "ex_gp",
     "Đặt A bằng 1011, B bằng 0110, C0 bằng 0. "
     "Tín hiệu chạy vào cả bốn cột cùng lúc. "
     "G bằng 0010, P bằng 1101. "
     "Cột 1 cả hai bit là 1 nên G1 sáng: cột này chắc chắn nhớ ra, không cần biết nhớ vào. "
     "P1 tắt, nghĩa là cột 1 không truyền nhớ từ dưới lên."),
    (75.93, "ex_carry",
     "G, P và C0 vào khối tính nhớ. Một tầng AND, rồi một tầng OR. "
     "Mọi bit nhớ ra cùng lúc: C4 C3 C2 C1 C0 bằng 1 1 1 0 0. "
     "C4 bằng P3 nhân P2 nhân G1, bằng 1. Không phải chờ C1 rồi C2 rồi C3."),
    (125.80, "ex_sum",
     "Bit tổng là P XOR C. S3 S2 S1 S0 bằng 0001, ghép C4 thành 10001 nhị phân, đúng bằng 17. "
     "Cùng kết quả với ripple-carry, nhưng nhớ không phải chạy bộ qua từng tầng."),
    (169.65, "recap",
     "Tóm lại: G bằng A nhân B, sinh nhớ. P bằng A XOR B, truyền nhớ. "
     "C i cộng 1 bằng G i cộng P i nhân C i, mở ra chỉ còn G, P và C0. "
     "Bốn bit chỉ khoảng hai tầng cổng, không phải n nhân thời gian một full adder. "
     "Tổng quát, cây CLA cho độ trễ log n."),
]
