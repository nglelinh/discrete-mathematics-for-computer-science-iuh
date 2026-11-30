"""Lời dẫn tiếng Việt cho reel half_adder_sum_sop.py (bài 13-02).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình xây bit tổng của mạch cộng nửa, chỉ từ bảng chân trị. "
     "Câu hỏi đơn giản: đèn S sáng khi nào?"),
    (7.35, "sim",
     "S bằng 1 ở đúng hai hàng: 01 và 10. Mỗi hàng một minterm. "
     "Hàng 01 cho minterm A' B, hàng 10 cho minterm A B'. "
     "Hai cổng AND, một cổng OR: đó là dạng SOP chuẩn. Mình cho tín hiệu chạy cả bốn hàng."),
    (18.40, "ex_00",
     "Hàng 00: cả hai công tắc tắt. A' bằng 1 nhưng B bằng 0, nên minterm thứ nhất tắt. "
     "A bằng 0 nên minterm A B' cũng tắt. Đèn S tắt."),
    (51.53, "ex_01",
     "Hàng 01: A tắt, B bật. A' và B cùng bằng 1, đúng minterm m1. "
     "Cổng A' B sáng, OR đưa ra, đèn S sáng."),
    (86.87, "ex_10",
     "Hàng 10: A bật, B tắt. Lần này A và B' cùng bằng 1, đúng minterm m2. "
     "Cổng A B' sáng, đèn S vẫn bằng 1."),
    (122.20, "ex_11",
     "Hàng 11: hai bit giống nhau, không minterm nào khớp. "
     "Cả hai AND tắt, đèn S tắt. S chỉ sáng khi hai bit khác nhau."),
    (157.38, "recap",
     "Tóm lại: S bằng 1 đúng ở hai hàng 01 và 10. "
     "Hai minterm, S bằng A' B cộng A B'. "
     "Đó chính là phép XOR: S bằng A XOR B. Cổng XOR chỉ là cách viết gọn mạch SOP này."),
]
