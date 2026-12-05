"""Lời dẫn tiếng Việt cho reel mux.py.

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình xem bộ chọn kênh hai sang một, tiếng Anh gọi là multiplexer. "
     "Bit S chọn một trong hai ngõ I0, I1 đưa ra đèn Y."),
    (17.89, "sim",
     "Ba công tắc: I0, I1 và S. S đi lên một bus, rẽ vào cổng đảo cho ra S' và vào cổng AND dưới. "
     "AND trên nhận I0 và S'. AND dưới nhận I1 và S. Cổng OR gom hai nhánh, thắp đèn Y."),
    (42.86, "ex_s0",
     "Giữ I0 bằng 0, I1 bằng 1, đặt S bằng 0. "
     "S' bằng 1 nên AND trên được phép mở, nhưng I0 bằng 0 nên nhánh trên tắt. "
     "AND dưới nhận S bằng 0 nên cũng tắt. Đèn Y tắt: S bằng 0 đã chọn I0, mà I0 bằng 0."),
    (77.03, "ex_s1",
     "Cùng I0, I1, chỉ bật S lên 1. S' tắt, AND trên đóng. "
     "AND dưới nhận I1 và S, cả hai là 1, tín hiệu chạy qua OR, đèn Y sáng. "
     "S bằng 1 chọn I1, I1 bằng 1."),
    (114.39, "ex_i0",
     "Đổi dữ liệu: I0 bằng 1, I1 bằng 0, S lại bằng 0. "
     "Lần này AND trên đủ 1, đèn Y sáng. S bằng 0 luôn lấy I0, dù I0 là 0 hay 1."),
    (148.76, "ex_i1",
     "Bật S lên 1, I1 bằng 0 nên đèn Y tắt. "
     "Cùng một mạch, chỉ đổi bit chọn là đổi ngõ được đưa ra Y. Không lưu trạng thái."),
    (183.68, "recap",
     "Tóm lại: S bằng 0 lấy I0, S bằng 1 lấy I1. "
     "Viết gọn Y bằng I0 nhân S' cộng I1 nhân S. "
     "Đúng vai trò if–else ở phần cứng. Trong ALU, opcode chính là bit chọn của MUX."),
]
