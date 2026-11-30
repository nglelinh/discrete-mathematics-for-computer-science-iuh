"""Lời dẫn tiếng Việt cho reel nand_to_adder.py (bài 09-04).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình xem phép cộng thực chất chỉ là logic. "
     "Transistor là công tắc 0/1, ghép thành cổng NAND, rồi thành bộ cộng."),
    (7.35, "nand",
     "Hai công tắc vào một cổng NAND, đèn Y ở ngõ ra. "
     "NAND tắt đúng khi cả hai đầu vào đều bằng 1."),
    (12.10, "nand_00",
     "A và B đều tắt: tích bằng 0, NAND đảo lại, đèn Y sáng."),
    (24.57, "nand_11",
     "Cả hai bật: đây là trường hợp duy nhất đèn Y tắt."),
    (39.23, "ha",
     "Từ NAND, mình dựng half adder. N1 là A NAND B. "
     "Ba cổng N2, N3, N4 tạo XOR cho bit tổng S. N5 đảo N1, cho ra bit nhớ C bằng A nhân B."),
    (45.13, "ha_10",
     "Thử 1 cộng 0: S sáng, C tắt. Tổng viết 01 nhị phân."),
    (68.07, "ha_11",
     "1 cộng 1: S tắt, C sáng, viết 10 nhị phân. Cùng mạch, chỉ toàn cổng NAND."),
    (93.35, "add2",
     "Bây giờ chạy tay 3 cộng 2 trên bộ cộng 2-bit. A bằng 11, B bằng 10. Cộng từ bit thấp."),
    (97.90, "ex_3plus2",
     "Bit 0 là half adder: 1 XOR 0 bằng 1, nhớ C1 bằng 0. "
     "C1 đi lên full adder, không nhớ. "
     "Bit 1: 1 XOR 1 XOR 0 bằng 0, nhớ ra C2 bằng 1. "
     "Ghép C2 S1 S0 bằng 101 nhị phân, đúng bằng 5."),
    (136.73, "bit8",
     "Mở rộng thành chuỗi 8 full adder, từ FA0 lên FA7. "
     "Nhớ phải đi hết 8 tầng. Số bit càng lớn, chuỗi nhớ càng chậm."),
    (154.78, "recap",
     "Tóm lại: transistor là công tắc, NAND là viên gạch. "
     "AND và XOR, tức half adder, đều dựng được chỉ từ NAND. "
     "3 cộng 2 trên bộ cộng 2-bit ra 101, bằng 5. "
     "Ghép thêm tầng thì được 8-bit, 64-bit. Nhớ lan từng bậc, nên số bit lớn thì chậm hơn."),
]
