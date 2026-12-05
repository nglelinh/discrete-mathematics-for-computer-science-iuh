"""Lời dẫn tiếng Việt cho reel decoder.py.

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình xem bộ giải mã hai sang bốn, tiếng Anh gọi là decoder. "
     "Hai bit địa chỉ A1 A0 bật đúng một trong bốn đèn Y0 đến Y3."),
    (19.18, "sim",
     "A1 và A0 mỗi bit đi vào một cổng đảo, cho ra A1' và A0'. "
     "Bốn cổng AND, mỗi cổng một minterm: Y0 là A1' A0', Y1 là A1' A0, Y2 là A1 A0', Y3 là A1 A0. "
     "Tại mỗi thời điểm chỉ một đèn sáng — đó là mã one-hot."),
    (51.15, "ex_00",
     "Đặt A bằng 00. Cả hai công tắc tắt, nên hai tín hiệu đảo đều bằng 1. "
     "Chỉ AND của Y0 nhận đủ hai tín hiệu đảo. Đèn Y0 sáng, ba đèn kia tắt."),
    (85.60, "ex_01",
     "Bật A0 lên 1, A1 vẫn 0. A1' và A0 cùng bằng 1, chỉ Y1 đủ điều kiện. "
     "Đèn nhảy sang Y1. Vẫn đúng một đèn sáng."),
    (120.05, "ex_10",
     "A bằng 10: A1 bật, A0 tắt. A1 và A0' cùng bằng 1, chỉ Y2 sáng. "
     "Hai bit địa chỉ bằng 2, đúng ngõ số 2 được chọn."),
    (154.50, "ex_11",
     "A bằng 11: cả hai công tắc bật, chỉ Y3 sáng. "
     "Bốn trường hợp, bốn đèn, không bao giờ sáng hai đèn cùng lúc."),
    (191.00, "recap",
     "Tóm lại: hai bit vào, bốn ngõ ra one-hot. Y i bằng 1 đúng khi A1 A0 bằng i. "
     "Y0 bằng A1' A0', Y1 bằng A1' A0, Y2 bằng A1 A0', Y3 bằng A1 A0. "
     "Dùng để chọn thanh ghi, giải mã opcode, hoặc làm ROM nhỏ."),
]
