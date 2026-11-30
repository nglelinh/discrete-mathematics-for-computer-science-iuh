"""Lời dẫn tiếng Việt cho reel carry_lookahead.py.

Bản phát hành đầu tiên là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm được ghi từ mốc Marks khi render bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình nói về bộ cộng tính trước nhớ, tiếng Anh gọi là carry lookahead."),
    (9.25, "bottleneck",
     "Nhớ lại bộ cộng lan truyền nhớ: muốn ra C4, phải chờ C1, rồi C2, rồi C3. "
     "Độ trễ t_RCA xấp xỉ n nhân t_FA, tỉ lệ với số bit. "
     "Làm sao tính nhớ mà không chờ lan từng bậc?"),
    (29.20, "gp",
     "Tại mỗi cột i, mình không nhìn Cin, mà hỏi hai việc. "
     "Thứ nhất, G_i bằng A_i nhân B_i: nếu cả hai bit đều một, cột này chắc chắn sinh nhớ, không cần biết Cin. "
     "Thứ hai, P_i bằng A_i XOR B_i: nếu đúng một trong hai bit bằng một, nhớ vào sẽ đi xuyên qua."),
    (50.80, "recurrence",
     "Nhớ ra cột i luôn là C i cộng một bằng G_i cộng P_i nhân C_i. "
     "Mở công thức ra vài bước, C1 rồi C2 rồi C4, tất cả viết được bằng G, P và C0 — không cần chờ lan. "
     "Cụ thể, C4 bằng G3, cộng P3 G2, cộng P3 P2 G1, cộng P3 P2 P1 G0, cộng P3 P2 P1 P0 C0."),
    (74.85, "example_gp",
     "Lấy lại phép cộng trong bài: một-không-một-một cộng không-một-một-không, tức mười một cộng sáu, C0 bằng không. "
     "Lập bảng G và P theo từng cột. "
     "Cột 1 đáng chú ý: A và B cùng bằng một, nên G1 bằng một, P1 bằng không — cột này tự sinh nhớ. "
     "Viết theo thứ tự bit cao xuống thấp: G bằng không-không-một-không, P bằng một-một-không-một."),
    (99.85, "plug_c4",
     "Thay vào C4, không chờ lan. G3 bằng không. P3 G2 bằng không. "
     "P3 P2 G1 bằng một nhân một nhân một, bằng một. "
     "Hai số hạng còn lại đều nhân với không, bằng không. "
     "Vậy C4 bằng một, nhờ đúng một số hạng P3 P2 G1. "
     "Chỉ hai tầng cổng, AND rồi OR, không phải bốn lần chờ t_FA."),
    (124.75, "sums",
     "Đã có mọi bit nhớ cùng lúc. Bit tổng là XOR quen thuộc: S_i bằng P_i XOR C_i. "
     "Lần lượt ra S bằng một, không, không, không. "
     "Ghép C4 và bốn bit S: một-không-không-không-một, bằng mười bảy."),
    (145.80, "delay",
     "G_i và P_i tính song song, chỉ một tầng AND hoặc XOR. "
     "Mọi bit nhớ ra từ G, P và C0, qua vài tầng AND–OR, không chờ lan. "
     "Bốn bit thì C4 ổn định sau khoảng hai tầng cổng. Tổng quát, cây CLA cho độ trễ cỡ log n."),
    (167.25, "recap",
     "Tóm lại: G_i sinh nhớ, P_i truyền nhớ. "
     "C i cộng một bằng G_i cộng P_i C_i, mở hết ra thành biểu thức của G, P và C0. "
     "Cùng ví dụ mười một cộng sáu, C4 bằng P3 P2 G1, bằng một, chỉ sau hai tầng cổng — không ripple."),
]
