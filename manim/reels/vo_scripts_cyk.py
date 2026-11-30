"""Lời dẫn tiếng Việt cho reel cyk.py (bài 19-11).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Bảy đoạn, mỗi đoạn phủ vài thay đổi trên hình. Thời điểm từ Marks bản 1080p60;
mỗi đoạn phải kết thúc trước mốc tiếp theo.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.55, "hook",
     "Chuỗi a a b b trông giống a mũ n b mũ n. "
     "Nhưng máy không được đoán, phải kiểm tra từng đoạn. "
     "Câu hỏi: aabb có thuộc văn phạm không? Nếu cứ viết dẫn xuất thì dễ bị vòng lặp."),
    (16.22, "len1",
     "Văn phạm đã ở dạng chuẩn Chomsky: luật kết thúc A tới a, B tới b, và luật hai vế A tới BC. "
     "Dựng bảng tam giác, mỗi ô là một đoạn con, ô đỉnh là cả aabb. "
     "Hàng đáy, độ dài 1: hai chữ a cho hai A, hai chữ b cho hai B."),
    (52.15, "len2",
     "Đoạn dài hơn: thử mọi chỗ cắt, lấy ô trái nhân ô phải, xem có luật không. "
     "Đoạn a a thành A A, không có luật, ô rỗng. "
     "Đoạn a b thành A B, có luật S tới A B, viết S. "
     "Đoạn b b không có luật, ô rỗng."),
    (83.08, "len3",
     "Độ dài 3, mỗi ô có hai cách cắt. "
     "Đoạn a a b: A nhân S không có luật, ô rỗng nhân B cũng rỗng. "
     "Đoạn a b b: cắt sau a thì chưa được, cắt trước b cuối thì S nhân B thành S B, có luật X tới S B, viết X."),
    (120.42, "len4",
     "Ô đỉnh, cả chuỗi, ba cách cắt. Chỉ cần một cách cho ra S là đủ. "
     "Cắt giữa và cắt trước b cuối đều không ra S. "
     "Cắt sau a đầu: A nhân X thành A X, có luật S tới A X, viết S lên đỉnh."),
    (143.15, "result",
     "S nằm ở ô đỉnh, vậy aabb thuộc ngôn ngữ. Không cần quay lui, chỉ tra bảng. "
     "Đường vừa dùng: S tới A X, X tới S B, S tới A B. Đúng a a b b."),
    (158.95, "puzzle",
     "Đố bạn: nếu chuỗi là a b a b, ô đỉnh còn S không? "
     "Viết câu trả lời ở bình luận, mình sẽ đọc hết."),
]
