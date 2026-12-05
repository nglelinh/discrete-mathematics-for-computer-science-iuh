"""Lời dẫn tiếng Việt cho reel comparator.py.

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình xem bộ so sánh một bit, tiếng Anh gọi là comparator. "
     "Hai công tắc A, B, ba đèn: EQ bằng nhau, GT là A lớn hơn, LT là A nhỏ hơn."),
    (23.82, "sim",
     "A và B vào cổng XOR, rồi đảo, cho ra EQ. "
     "B đi qua cổng đảo thành B', AND với A cho ra GT. "
     "A đảo thành A', AND với B cho ra LT. Mình thử cả bốn cặp bit."),
    (38.73, "ex_00",
     "A bằng 0, B bằng 0: hai bit bằng nhau. "
     "A XOR B bằng 0, đảo lại đèn EQ sáng. GT và LT tắt."),
    (73.98, "ex_01",
     "A bằng 0, B bằng 1: A nhỏ hơn B. "
     "LT bằng A' nhân B, bằng 1. EQ và GT tắt."),
    (109.23, "ex_10",
     "A bằng 1, B bằng 0: A lớn hơn B. "
     "GT bằng A nhân B', bằng 1. Một lớn hơn không."),
    (144.48, "ex_11",
     "A bằng 1, B bằng 1: lại bằng nhau, đèn EQ sáng. "
     "Đúng một trong ba đèn sáng ở mọi trường hợp."),
    (181.78, "recap",
     "Tóm lại: EQ bằng đảo của A XOR B, GT bằng A nhân B', LT bằng A' nhân B. "
     "Đúng một trong ba ngõ bằng 1. Mạch tổ hợp, không giữ trạng thái. "
     "Số n bit thì so từ bit cao nhất trở xuống: bit đầu tiên khác nhau quyết định lớn hơn hay nhỏ hơn."),
]
