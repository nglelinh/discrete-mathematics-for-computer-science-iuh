"""Lời dẫn tiếng Việt cho reel decoder.py.

Bản phát hành đầu tiên là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm được ghi từ mốc Marks khi render bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình nói về bộ giải mã hai-trên-bốn, tiếng Anh gọi là decoder."),
    (10.55, "idea",
     "Hai bit địa chỉ A1 A0 kích hoạt đúng một trong bốn ngõ ra Y0, Y1, Y2, Y3. "
     "Y_i bằng một khi và chỉ khi số A1 A0 bằng i. "
     "Tại mỗi thời điểm chỉ một ngõ bằng một, ba ngõ kia bằng không — đó là mã one-hot."),
    (38.05, "minterms",
     "Mỗi ngõ ra chính là một minterm. "
     "Y0 bằng không A1 nhân không A0, tức m0. "
     "Y1 bằng không A1 nhân A0, tức m1. "
     "Y2 bằng A1 nhân không A0, tức m2. "
     "Y3 bằng A1 nhân A0, tức m3. "
     "Bốn minterm của hai biến, không thiếu không thừa."),
    (64.80, "truth",
     "Bảng chân trị làm rõ điều đó. "
     "A bằng không-không, chỉ Y0 bật. "
     "A bằng không-một, chỉ Y1 bật. "
     "A bằng một-không, chỉ Y2 bật. "
     "A bằng một-một, chỉ Y3 bật."),
    (98.75, "diagram",
     "Sơ đồ: đảo A1 và A0 bằng hai cổng NOT, rồi bốn cổng AND, mỗi cổng một minterm. "
     "Ví dụ A1 A0 bằng một-không: chỉ AND của Y2 nhận đủ hai tín hiệu một. "
     "Y2 bằng một, còn Y0, Y1, Y3 bằng không."),
    (125.65, "apps",
     "Dùng để làm gì? Chọn một thanh ghi trong tập thanh ghi: địa chỉ A1 A0 bật đúng một đường enable. "
     "Giải mã mã lệnh, opcode: mỗi tổ hợp bit chọn đúng một phép toán. "
     "Hoặc xây bộ nhớ ROM đơn giản, mỗi minterm là một dòng nhớ."),
    (153.60, "recap",
     "Tóm lại: hai-trên-bốn, hai bit vào, bốn ngõ ra one-hot. Y_i bằng một đúng khi A1 A0 bằng i. "
     "Mỗi Y_i là một minterm. Sơ đồ gồm đảo A1, A0 rồi bốn cổng AND. "
     "Dùng để chọn thanh ghi, giải mã opcode, hoặc làm ROM nhỏ."),
]
