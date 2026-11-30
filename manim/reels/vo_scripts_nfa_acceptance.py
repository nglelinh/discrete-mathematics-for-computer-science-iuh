"""Lời dẫn tiếng Việt cho reel nfa_acceptance.py (bài 18-03).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.55, "title",
     "Xin chào. Hôm nay mình chạy một NFA nhận các chuỗi kết thúc bằng 0 1. "
     "Khác DFA, mỗi cặp trạng thái và ký tự có thể có nhiều mũi tên, hoặc không có mũi nào. "
     "Máy như nhiều bản sao chạy song song: tập S là tập các trạng thái đang sống."),
    (28.75, "run_001",
     "Chạy tay chuỗi 0 0 1. Bắt đầu S bằng q0. "
     "Đọc 0, từ q0 đi được cả vòng về q0 lẫn mũi 0 sang q1, nên S thành q0 và q1. "
     "Đọc 0 nữa, q1 không có mũi 0 nên bản sao đó chết, q0 lại tách thành q0 và q1. "
     "Đọc 1, q0 ở lại q0, q1 đi sang q2. S thành q0 và q2."),
    (74.65, "accept",
     "Hết chuỗi, S có q2, mà q2 thuộc F. Máy chấp nhận. "
     "Chỉ cần một bản sao sống sót ở trạng thái kết thúc là đủ."),
    (84.00, "run_010",
     "Thử chuỗi 0 1 0, trông gần giống nhưng 01 không nằm ở cuối. "
     "Đọc 0, S thành q0 và q1. Đọc 1, q0 ở lại q0, q1 sang q2. "
     "Lúc này đã ghé q2, nhưng chuỗi chưa hết."),
    (128.10, "reject",
     "Đọc 0 cuối, q2 không có mũi 0 nên bản sao đó chết, q0 lại tách thành q0 và q1. "
     "Hết chuỗi, S là q0 và q1, không có q2. Máy từ chối. "
     "Từng đi qua trạng thái kết thúc giữa chừng không đủ, phải còn sống ở F khi hết chữ."),
    (142.70, "recap",
     "Tóm lại: delta của NFA trả về một tập con, không phải đúng một trạng thái. "
     "Mỗi ký tự, mọi bản sao đi mọi mũi tên đúng nhãn; không có mũi thì bản sao đó chết. "
     "Trạng thái của máy là cả tập S. Chấp nhận khi S cuối giao F khác rỗng. "
     "Sức mạnh vẫn bằng DFA, mình sẽ dựng tập con ở bài 18.5."),
]
