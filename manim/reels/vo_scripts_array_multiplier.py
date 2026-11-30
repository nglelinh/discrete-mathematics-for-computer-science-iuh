"""Lời dẫn tiếng Việt cho reel array_multiplier.py.

Bản phát hành đầu tiên là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm được ghi từ mốc Marks khi render bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình nói về mạch nhân mảng hai nhân hai, tiếng Anh gọi là array multiplier."),
    (9.25, "idea",
     "Nhân hai số không dấu n bit giống phép nhân đặt tính bằng tay. "
     "A nhân B bằng tổng các tích A_i nhân B_j, rồi nhân với hai mũ i cộng j. "
     "Mỗi tích bit A_i B_j do một cổng AND, gọi là tích riêng phần. "
     "Các bit cùng trọng số thì cộng lại bằng half adder và full adder."),
    (32.80, "longhand",
     "Với hai bit: viết a1 a0, nhân với b1 b0. "
     "Hàng b0 cho a1b0 và a0b0, nằm bên phải. "
     "Hàng b1 cho a1b1 và a0b1, dịch trái một cột vì nhân với hai mũ một. "
     "Cộng theo cột ra bốn bit p3 p2 p1 p0."),
    (48.45, "exprs",
     "Viết công thức. p0 chính là a0 b0. "
     "p1 bằng a1b0 XOR a0b1, và nhớ c1 bằng a1b0 nhân a0b1 — đó là một half adder. "
     "p2 và p3 lấy từ half adder thứ hai: cộng a1b1 với c1. "
     "Bốn cổng AND và hai half adder là đủ."),
    (74.75, "diagram",
     "Sơ đồ mạch: bốn khối AND tạo bốn tích riêng phần. p0 đi thẳng ra từ a0 nhân b0. "
     "Half adder thứ nhất nhận a1b0 và a0b1, cho ra p1 và nhớ c1. "
     "Half adder thứ hai nhận a1b1 và c1, cho ra p2 và p3."),
    (101.90, "example",
     "Ví dụ trong bài: A bằng một-một, B bằng một-một, tức ba nhân ba. Mọi tích riêng phần đều bằng một. "
     "p0 bằng một. p1 bằng một XOR một, bằng không, nhớ c1 bằng một. "
     "Half adder của một cộng một cho p2 bằng không, p3 bằng một. "
     "Kết quả một-không-không-một, bằng chín. Đúng ba nhân ba."),
    (132.95, "complexity",
     "Tổng quát, số cổng AND là n bình phương, mỗi cặp bit một cổng. "
     "Số bộ cộng bậc theta n bình phương trong mạch mảng cổ điển. "
     "Độ rộng kết quả là hai n bit, với số nguyên không dấu."),
    (154.40, "recap",
     "Tóm lại: tích riêng phần A_i B_j do cổng AND, cộng theo cột giống nhân đặt tính. "
     "Hai nhân hai: p0 bằng a0b0, p1 và c1 từ một half adder, p2 và p3 từ half adder thứ hai. "
     "Một-một nhân một-một bằng một-không-không-một, bằng chín. Tổng quát n bình phương cổng AND, kết quả hai n bit."),
]
