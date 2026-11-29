"""Lời dẫn tiếng Việt cho reel ripple_carry.py.

Bản phát hành đầu tiên là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm được ghi từ mốc Marks khi render bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình nói về bộ cộng lan truyền nhớ, tiếng Anh gọi là ripple-carry adder."),
    (9.05, "idea",
     "Ý tưởng rất thẳng: muốn cộng hai số n bit, mình tách thành n cột. "
     "Mỗi cột i làm đúng một phép cộng ba bit bằng một full adder: "
     "Ai cộng Bi cộng nhớ vào Ci, cho ra bit tổng Si và nhớ ra C i cộng một. "
     "Khi cộng không dấu, C0 bằng không. Kết quả gồm n bit tổng S, cộng thêm bit nhớ ra Cn."),
    (29.75, "chain",
     "Vẽ bốn full adder mắc nối tiếp. Bit thấp ở dưới, bit cao ở trên. "
     "Nhớ đi từ dưới lên: Cout của FA0 trở thành Cin của FA1, rồi FA2, rồi FA3. "
     "Đó chính là «lan truyền nhớ» — ripple."),
    (51.20, "ex_add",
     "Thử phép cộng trong bài: một-không-một-một cộng không-một-một-không, tức mười một cộng sáu. "
     "Cột 0: một cộng không cộng nhớ không, ra tổng một, nhớ không. "
     "Cột 1: một cộng một cộng nhớ không bằng hai, tổng không, nhớ một. "
     "Cột 2: không cộng một cộng nhớ một bằng hai, tổng không, nhớ một. "
     "Cột 3: một cộng không cộng nhớ một bằng hai, tổng không, nhớ một. "
     "Ghép C4 và bốn bit S: một-không-không-không-một, đúng bằng mười bảy."),
    (88.70, "delay",
     "Điểm yếu nằm ở độ trễ. Bit nhớ phải chạy tuần tự qua từng tầng. "
     "Tầng i phải chờ Ci từ tầng trước. Nên t_RCA xấp xỉ n nhân t_FA. "
     "Với n bằng 64, độ trễ trở nên đáng kể. Đó là lý do có carry lookahead: "
     "tính trước các bit nhớ, không chờ lan từng bậc."),
    (113.20, "sub",
     "Muốn tính A trừ B, không cần mạch trừ riêng. "
     "A trừ B bằng A cộng đảo B cộng một — số bù hai. "
     "Đảo từng bit của B bằng cổng NOT, hoặc XOR với một, rồi đặt C0 bằng một. Cùng một bộ cộng. "
     "Ví dụ năm trừ ba: A là không-một-không-một, B là không-không-một-một. "
     "Đảo B được một-một-không-không, cộng thêm C0 bằng một. "
     "Kết quả năm bit là một-không-không-một-không. Lấy bốn bit thấp: không-không-một-không, bằng hai. Đúng năm trừ ba."),
    (154.60, "recap",
     "Tóm lại: n full adder mắc nối tiếp, nhớ lan từ bit thấp đến bit cao, độ trễ tỉ lệ n. "
     "Cột 0 có thể dùng half adder vì C0 bằng không. "
     "Muốn trừ thì đảo B, đặt C0 bằng một — vẫn cùng bộ cộng. "
     "Để nhanh hơn khi n lớn, ta tính trước nhớ bằng carry lookahead. Hẹn gặp lại ở video đó."),
]
