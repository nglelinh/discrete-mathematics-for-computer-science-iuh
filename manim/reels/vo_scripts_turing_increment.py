"""Lời dẫn tiếng Việt cho reel turing_increment.py (bài 18-12).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.55, "title",
     "Xin chào. Hôm nay mình chạy một máy Turing để cộng 1 vào số nhị phân 1 0 1 1, "
     "tức là 11. Không cần CPU phức tạp: một băng, một đầu đọc, "
     "và hai trạng thái làm việc cũng cộng được nhớ nhị phân."),
    (11.75, "go_right",
     "Băng đang giữ 1 0 1 1, hai bên là ô trống. Đầu đọc đứng ở bit trái, trạng thái q_right. "
     "Quy tắc đơn giản: còn gặp 0 hoặc 1 thì giữ nguyên, đi sang phải, tìm ô trống sau số."),
    (79.60, "carry",
     "Gặp ô trống rồi. Máy quay trái, sang q_carry, bắt đầu cộng 1 từ bit thấp. "
     "Gặp 1 thì viết 0, giữ nhớ, đi tiếp sang trái. "
     "Cứ thế: 1 thành 0, rồi 1 thành 0 nữa."),
    (131.90, "done",
     "Gặp 0, viết 1, hết nhớ, chuyển sang q_accept và dừng. "
     "Băng thành 1 1 0 0, tức 12. 11 cộng 1 bằng 12. "
     "Hai trạng thái làm việc đã cộng nhớ cho chuỗi dài tùy ý."),
    (144.00, "recap",
     "Tóm lại: máy Turing là băng cộng đầu đọc cộng trạng thái. "
     "Mỗi bước đọc, ghi, dịch trái hoặc phải, rồi đổi trạng thái. "
     "q_right đi tới ô trống sau số. q_carry cộng nhớ: 1 thành 0 rồi tiếp, 0 thành 1 rồi dừng. "
     "Luận đề Church–Turing: đây chính là mô hình của thuật toán."),
]
