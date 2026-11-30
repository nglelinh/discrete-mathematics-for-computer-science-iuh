"""Lời dẫn tiếng Việt cho reel comparator.py.

Bản phát hành đầu tiên là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm được ghi từ mốc Marks khi render bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình nói về bộ so sánh một bit, tiếng Anh gọi là comparator."),
    (10.23, "idea",
     "Cho hai bit A và B, mạch tổ hợp trả lời cùng lúc ba việc: A bằng B, A lớn hơn B, hay A nhỏ hơn B. "
     "Đúng một trong ba tín hiệu bằng một, vì hai bit chỉ có thể bằng, lớn hơn, hoặc nhỏ hơn."),
    (33.73, "expr",
     "EQ, tức A bằng B, là đảo của A XOR B. Cũng viết A nhân B, cộng không A nhân không B. "
     "GT, A lớn hơn B, bằng A nhân không B: A bằng một và B bằng không. "
     "LT, A nhỏ hơn B, bằng không A nhân B: A bằng không và B bằng một."),
    (57.73, "truth",
     "Bảng chân trị bốn hàng. Không và không: bằng nhau, EQ bằng một. "
     "Không nhỏ hơn một: LT bằng một. "
     "Một lớn hơn không: GT bằng một. "
     "Một và một: lại bằng nhau, EQ bằng một."),
    (87.28, "diagram",
     "Sơ đồ cổng: XOR rồi đảo cho EQ. "
     "GT lấy A nhân với đảo của B. LT lấy đảo của A nhân với B."),
    (102.58, "examples",
     "Hai ví dụ. A bằng một, B bằng không: EQ bằng không, GT bằng một, LT bằng không. Một lớn hơn không. "
     "A bằng một, B bằng một: A XOR B bằng không, đảo lại EQ bằng một. GT và LT bằng không. Hai bit bằng nhau."),
    (128.33, "nbit",
     "Muốn so sánh hai số n bit, đi từ bit cao nhất, MSB, xuống. "
     "Tại bit cao nhất khác nhau: A_i bằng một, B_i bằng không thì A lớn hơn B; ngược lại A nhỏ hơn B. Dừng ngay. "
     "Nếu bằng nhau, chuyển xuống bit kế. Mọi bit bằng thì hai số bằng nhau."),
    (153.83, "recap",
     "Tóm lại: EQ bằng đảo của A XOR B, GT bằng A nhân không B, LT bằng không A nhân B. "
     "Đúng một trong ba ngõ bằng một. Mạch tổ hợp, không giữ trạng thái. "
     "Số n bit: ghép tầng từ MSB xuống thấp dần."),
]
