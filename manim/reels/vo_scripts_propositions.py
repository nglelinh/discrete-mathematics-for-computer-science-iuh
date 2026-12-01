"""Lời dẫn tiếng Việt cho reel propositions.py (bài 01-01).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Tám đoạn, mỗi đoạn phủ vài thay đổi trên hình. Thời điểm từ Marks bản 1080p60;
mỗi đoạn phải kết thúc trước mốc tiếp theo.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Câu này: 17 là số nguyên tố. Cho vào cửa mệnh đề, hay cửa không? "
     "Câu trần thuật, chân trị xác định: đúng. Đây là mệnh đề."),
    (27.05, "false",
     "Còn câu 2 cộng 2 bằng 5. Sai rồi — vậy có phải mệnh đề không? "
     "Vẫn là mệnh đề. Mệnh đề sai vẫn là mệnh đề. Đừng nhầm với câu đúng."),
    (52.65, "cmd",
     "Hãy đóng cửa lại! Câu mệnh lệnh, không có đúng hay sai. Không phải mệnh đề."),
    (77.65, "open",
     "x cộng 3 bằng 7. Khi x bằng 4 thì đúng, khi x bằng 0 thì sai. "
     "Chứa biến tự do, đúng sai tùy x. Đây là vị từ, chưa phải mệnh đề."),
    (103.85, "mars",
     "Trên sao Hỏa từng có nước lỏng. Ta chưa chắc biết, nhưng vẫn là mệnh đề. "
     "Chân trị tồn tại khách quan, dù ta đã biết hay chưa."),
    (129.85, "liar",
     "Câu này là sai. Nếu đúng thì hóa sai, nếu sai thì hóa đúng. "
     "Nghịch lý kẻ nói dối: vừa đúng vừa sai. Vi phạm nguyên lý nhị trị — không phải mệnh đề."),
    (157.00, "puzzle",
     "Đố bạn: hôm nay là thứ Hai. Là mệnh đề không? "
     "Viết có hoặc không ở bình luận, mình sẽ đọc hết."),
]
