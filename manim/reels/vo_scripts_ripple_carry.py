"""Lời dẫn tiếng Việt cho reel ripple_carry.py.

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình xem bộ cộng lan truyền nhớ, tiếng Anh gọi là ripple-carry adder."),
    (6.04, "hook",
     "Bốn full adder mắc nối tiếp, bit thấp ở dưới. "
     "Mình cho tín hiệu chạy từ FA0 lên FA3, xem bit nhớ lan từng bậc. Sau đó dùng cùng mạch để trừ."),
    (17.49, "sim",
     "Mỗi khối là một full adder. Bên trái là hai bit A và B của cột đó, bên phải là đèn tổng S. "
     "C0 ở dưới cùng. Nhớ đi từ dưới lên, ra đèn C4 ở trên."),
    (29.88, "ex_add",
     "Cộng 1011 với 0110, tức 11 cộng 6. C0 bằng 0. "
     "Cột 0: một cộng không, đèn S0 sáng, nhớ 0 đi lên. "
     "Cột 1: một cộng một, S1 tắt, nhớ 1 bắt đầu lan — nhìn dây vàng chạy lên. "
     "Cột 2 và cột 3 nhớ vẫn là 1, tiếp tục đi từng bậc. "
     "Cuối cùng C4 sáng, bốn đèn S là 0001. Kết quả 10001 nhị phân, đúng bằng 17. "
     "Nhớ phải chạy bộ qua từng tầng, nên độ trễ khoảng n nhân thời gian một full adder."),
    (95.15, "ex_sub",
     "Cùng mạch, làm phép trừ 5 trừ 3. Không cần mạch trừ riêng: A trừ B bằng A cộng đảo B cộng 1. "
     "A là 0101, B là 0011. Mình đảo từng bit của B thành 1100, rồi bật C0 lên 1. "
     "Tín hiệu chạy lại từ dưới lên. Bốn bit thấp ra 0010, đúng bằng 2."),
    (168.20, "recap",
     "Tóm lại, nhớ đi từ bit thấp lên bit cao, tầng sau phải chờ tầng trước. "
     "Muốn trừ thì đảo B và đặt C0 bằng 1, cùng một bộ cộng. "
     "Khi n lớn, có cách tính nhớ song song, gọi là carry lookahead."),
]
