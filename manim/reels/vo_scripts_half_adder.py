"""Lời dẫn tiếng Việt cho reel half_adder.py.

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm chính (title, sim, recap, end) lấy từ mốc Marks bản 1080p60.
Các mốc giữa các tổ hợp 00/01/10/11 ước từ cấu trúc cảnh, lệch dưới một giây.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình xem bộ nửa cộng, tiếng Anh gọi là half adder."),
    (5.81, "hook",
     "Hai công tắc A và B. Hai đèn: S là bit tổng, C là bit nhớ. "
     "Mình sẽ bật từng trường hợp, rồi theo dõi tín hiệu chạy trên mạch."),
    (17.72, "sim",
     "Đây là sơ đồ. A và B mỗi bên rẽ vào hai cổng: XOR ở trên và AND ở dưới. "
     "Ra XOR là đèn S, ra AND là đèn C. Bảng chân trị phía dưới sẽ sáng đúng hàng đang xét."),
    (33.29, "ex_00",
     "Bắt đầu với cả hai công tắc tắt. Tín hiệu 0 chạy vào cả hai cổng. "
     "XOR ra 0, AND ra 0, hai đèn đều tắt. 0 cộng 0 bằng 0."),
    (64.29, "ex_01",
     "Bật B lên 1, A vẫn 0. Tín hiệu 1 của B chạy vào XOR và AND. "
     "Hai bit khác nhau, XOR bật đèn S. AND không nhớ, đèn C tắt. 0 cộng 1 bằng 1."),
    (99.29, "ex_10",
     "Đổi lại: A bằng 1, B bằng 0. Cũng hai bit khác nhau, nên đèn S sáng, đèn nhớ tắt. "
     "1 cộng 0 cũng bằng 1."),
    (135.29, "ex_11",
     "Bây giờ cả hai công tắc đều 1. Đây là phép 1 cộng 1. "
     "XOR thấy hai bit giống nhau nên đèn S tắt. "
     "AND thấy cả hai là 1, bật đèn nhớ C. Kết quả viết 10 nhị phân, đúng bằng 2."),
    (177.77, "recap",
     "Tóm lại, sau khi xem mạch chạy: hai bit khác nhau thì đèn S sáng; "
     "cả hai là 1 thì đèn nhớ C sáng. Viết gọn: S bằng A XOR B, C bằng A nhân B. "
     "Mạch này không có nhớ vào, nên gọi là nửa bộ cộng. "
     "Cột sau nếu cần thêm nhớ vào, đó là full adder."),
]
