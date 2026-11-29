"""Lời dẫn tiếng Việt cho reel full_adder.py.

Bản phát hành đầu tiên là video không tiếng. File này để thu âm và ghép lời sau.
Định dạng: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks khi render bản 1080p60.
"""

BEATS = [
    (0.60, "title",
     "Tiếp theo là bộ cộng đầy đủ, tiếng Anh gọi là full adder. Nó cộng ba bit: A, B, và bit nhớ vào Cin."),
    (7.55, "why",
     "Bộ nửa cộng chưa đủ khi ta cộng hai số nhiều bit. Mỗi cột phải cộng ba thứ: bit A của cột đó, bit B của cột đó, và bit nhớ Cin từ cột bên phải."),
    (27.35, "arith",
     "Hệ thức số học rất gọn: A cộng B cộng Cin bằng hai lần Cout, cộng thêm S. S là bit tổng, Cout là bit nhớ ra. Cout bằng một khi ít nhất hai trong ba bit đầu vào bằng một."),
    (41.90, "truth_table",
     "Bảng chân trị có tám hàng, vì có ba đầu vào. Ví dụ: cả ba bằng không thì ra không. Không, một, một thì tổng bằng hai, viết một-không. Còn một cộng một cộng một bằng ba, viết một-một."),
    (65.60, "expr",
     "Bit tổng là XOR ba ngõ: S bằng A XOR B XOR Cin. Bit nhớ ra là hàm đa số: Cout bằng AB, cộng A Cin, cộng B Cin. Cách viết tương đương Cout bằng AB cộng với A XOR B, nhân Cin, rất tiện khi ghép từ hai half adder."),
    (89.70, "compose",
     "Cách dựng như sau. Bước một: HA1 nhận A và B, ra S1 bằng A XOR B, và C1 bằng AB. Bước hai: HA2 nhận S1 và Cin, ra S và C2. Bước ba: Cout là C1 hoặc C2, tức một cổng OR."),
    (111.15, "diagram",
     "Đây là sơ đồ khối. Hai hộp half adder mắc nối tiếp, cổng OR lấy nhớ ra. Tín hiệu S1 chạy từ HA1 sang HA2. Cin đi vào HA2. C1 và C2 gặp nhau ở cổng OR."),
    (132.10, "ex_101",
     "Thử A bằng một, B bằng không, Cin bằng một. Tổng là hai, nên S bằng không, Cout bằng một. Kết quả là một-không."),
    (147.10, "ex_111",
     "Bây giờ cả ba bit đều bằng một. Tổng là ba, nên S bằng một, Cout bằng một. Kết quả là một-một, đúng bằng ba."),
    (163.60, "recap",
     "Tóm lại: S bằng A XOR B XOR Cin, Cout bằng AB cộng với A XOR B nhân Cin. Hai half adder và một cổng OR tạo ra khối sẽ được mắc nối tiếp trong bộ cộng lan truyền nhớ."),
]
