"""Lời dẫn tiếng Việt cho reel generating_functions.py (bài 11-02).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Tám đoạn, mỗi đoạn phủ vài thay đổi trên hình. Thời điểm từ Marks bản 1080p60;
mỗi đoạn phải kết thúc trước mốc tiếp theo.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Hệ thức: a(n) bằng 3 lần số trước, cộng 2 mũ n. a(0) bằng 1. "
     "Có công thức đóng không, hay phải tính mãi?"),
    (16.65, "fill",
     "Số hạng đầu: a(0) bằng 1, cho sẵn. "
     "a(1): ba nhân một, cộng hai mũ một, bằng 5. "
     "a(2): ba nhân năm, cộng bốn, bằng 19."),
    (61.03, "a3",
     "a(3): ba nhân mười chín, cộng tám, bằng 65. Cứ thế thì mãi không xong."),
    (76.23, "pack",
     "Đóng cả dãy vào một hàm: G(x) bằng tổng a(n) x mũ n. "
     "Giải ra G(x) bằng 3 trên (1 trừ 3x), trừ 2 trên (1 trừ 2x). Hai chuỗi hình học."),
    (107.43, "geos",
     "Hàng trên: 3, 9, 27, 81 — tức 3 nhân 3 mũ n. "
     "Hàng dưới: 2, 4, 8, 16 — tức 2 nhân 2 mũ n."),
    (123.03, "match",
     "Trừ từng cột: 3 trừ 2 bằng 1, 9 trừ 4 bằng 5, 27 trừ 8 bằng 19, 81 trừ 16 bằng 65. "
     "Khớp đúng dãy vừa tính!"),
    (139.03, "formula",
     "Vậy a(n) bằng 3 mũ n cộng 1, trừ 2 mũ n cộng 1. Không cần nhân từng bước nữa."),
    (154.42, "puzzle",
     "Đố bạn: a(4) bằng 3 mũ 5 trừ 2 mũ 5. Ra bao nhiêu? "
     "Viết số ở bình luận, mình sẽ đọc hết."),
]
