"""Lời dẫn tiếng Việt cho reel dfa_acceptance.py (bài 18-01).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.55, "title",
     "Xin chào. Hôm nay mình chạy một DFA chỉ với hai trạng thái, "
     "để xem một chuỗi nhị phân có số bit 1 chẵn hay lẻ. "
     "Máy hữu hạn chỉ nhớ đúng một điều: từ đầu đến giờ, số bit 1 là chẵn hay lẻ."),
    (27.35, "delta",
     "Vòng đôi là trạng thái chấp nhận, cũng là chỗ xuất phát. "
     "Đọc 0 thì ở nguyên, đọc 1 thì đổi bên. "
     "Đặc trưng của DFA: mỗi cặp trạng thái và ký tự có đúng một mũi tên."),
    (55.07, "run_10110",
     "Chạy tay chuỗi 1 0 1 1 0. Bắt đầu ở chẵn, chưa đọc gì, số 1 đang chẵn. "
     "Mỗi lần đọc 1 thì đổi bên và đếm thêm một."),
    (102.15, "reject",
     "Hết chuỗi, dừng ở lẻ, không thuộc F. Có ba bit 1, là số lẻ. Máy từ chối."),
    (110.45, "run_1010",
     "Thử chuỗi ngắn hơn: 1 0 1 0."),
    (149.07, "accept",
     "Lần này dừng ở chẵn, thuộc F. Có đúng hai bit 1. Máy chấp nhận."),
    (157.97, "recap",
     "Tóm lại: DFA nhớ hữu hạn bằng hữu hạn trạng thái. "
     "Máy là bộ năm Q, sigma, delta, q0, F. "
     "Chạy là đọc từng ký tự, đi đúng một mũi tên. "
     "Chuỗi được nhận khi trạng thái cuối thuộc F. "
     "Ở đây F là chẵn. Máy chỉ nhớ chẵn hay lẻ, không đếm vô hạn."),
]
