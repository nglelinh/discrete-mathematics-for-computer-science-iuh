"""Lời dẫn tiếng Việt cho reel half_adder.py.

Bản phát hành đầu tiên là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm được ghi từ mốc Marks khi render bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình nói về bộ nửa cộng, tiếng Anh gọi là half adder."),
    (5.65, "hook",
     "Mình bắt đầu từ một phép cộng rất quen: một cộng một bằng hai. "
     "Viết bằng nhị phân thì hai là một-không. Nghĩa là kết quả cần hai bit: "
     "bit tổng, gọi là S, và bit nhớ, gọi là C. "
     "Mạch này là mạch tổ hợp: đầu ra chỉ phụ thuộc đầu vào lúc đó, không giữ trạng thái."),
    (23.40, "definition",
     "Viết cho gọn: A cộng B bằng hai lần C, cộng thêm S. "
     "S là bit tổng, C là bit nhớ. A và B chỉ nhận không hoặc một, và chưa có nhớ vào từ cột trước."),
    (38.50, "truth_table",
     "Lập bảng chân trị, bốn hàng thôi. "
     "Không cộng không ra không. Không cộng một ra một. Một cộng không cũng ra một. "
     "Còn một cộng một bằng hai, viết nhị phân là một-không: tổng S bằng không, nhớ C bằng một."),
    (58.65, "expr_s",
     "Nhìn cột S: nó bằng một đúng khi A và B khác nhau. Đó chính là cổng XOR. "
     "Viết ra: S bằng A XOR B, cũng chính là không A và B, hoặc A và không B."),
    (73.20, "expr_c",
     "Cột C thì đơn giản hơn. C bằng một chỉ khi cả hai bit đều bằng một. Đó là cổng AND. C bằng A nhân B."),
    (87.75, "diagram",
     "Bây giờ dựng sơ đồ. Hai ngõ vào A và B. "
     "Cổng XOR nhận cả hai, cho ra bit tổng S. "
     "Cùng hai tín hiệu ấy rẽ sang cổng AND, cho ra bit nhớ C."),
    (106.50, "ex_01",
     "Thử một trường hợp dễ: A bằng không, B bằng một. "
     "Hai bit khác nhau, XOR cho S bằng một. AND cho C bằng không. "
     "C và S ghép lại là không-một, đúng bằng một."),
    (119.10, "ex_11",
     "Bây giờ A bằng một, B bằng một. XOR cho S bằng không, vì hai bit giống nhau. "
     "AND cho C bằng một. C và S là một-không, đúng bằng hai."),
    (134.20, "why_half",
     "Vì sao gọi là nửa bộ cộng? Vì nó không có ngõ nhớ vào. "
     "Đủ để cộng hai bit độc lập, hoặc cộng cột bit thấp nhất, khi nhớ vào bằng không. "
     "Nhưng các cột giữa khi cộng hai số nhiều bit còn nhận nhớ từ cột bên phải. "
     "Muốn làm việc đó thì cần bộ cộng đầy đủ, tức full adder."),
    (155.85, "recap",
     "Tóm lại: S bằng A XOR B, C bằng A nhân B. "
     "Lối đi là bảng chân trị, rồi biểu thức Boole, rồi sơ đồ cổng. "
     "Các mạch tổ hợp còn lại trong bài này cũng đi đúng lối đó."),
]
