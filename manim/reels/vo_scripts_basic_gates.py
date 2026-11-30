"""Lời dẫn tiếng Việt cho reel basic_logic_gates.py (bài 13-03).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60; các nhịp hàng then chốt được
ước lượng từ cùng nhịp dựng.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình xem bảy cổng logic cơ bản. "
     "Hai công tắc A, B và một đèn Y. Mình lần lượt gắn từng cổng, "
     "bật mọi tổ hợp, xem đèn sáng khi nào."),
    (4.70, "and",
     "AND giống hai công tắc mắc nối tiếp: đèn sáng chỉ khi cả hai đều bật."),
    (23.90, "and_11",
     "Cả hai là 1: đèn Y sáng. AND chỉ sáng ở đúng một hàng này."),
    (28.72, "or",
     "OR giống hai công tắc mắc song song: đèn sáng nếu ít nhất một bên bật."),
    (39.06, "or_01",
     "Một bên bật là đủ. OR sáng ở ba hàng, chỉ tắt khi cả hai là 0."),
    (52.73, "not",
     "Cổng NOT là cổng đảo: 0 thành 1, 1 thành 0."),
    (63.47, "not_1",
     "A bằng 1 thì đèn tắt. NOT luôn đảo: sáng khi ngõ vào là 0."),
    (67.42, "nand",
     "NAND là AND rồi đảo. Đèn chỉ tắt khi cả hai ngõ vào đều bằng 1."),
    (87.00, "nand_11",
     "Cả hai là 1: lần này đèn tắt. Ngược đúng với AND vừa xem."),
    (91.68, "nor",
     "NOR là OR rồi đảo. Đèn chỉ sáng khi cả hai ngõ vào đều bằng 0."),
    (97.60, "nor_00",
     "Cả hai tắt: đèn NOR sáng. Các hàng còn lại đèn đều tắt."),
    (115.35, "xor",
     "XOR giống công tắc cầu thang: đèn sáng khi hai công tắc khác nhau."),
    (130.71, "xor_10",
     "Hai bên khác nhau: đèn sáng. Giống nhau thì tắt."),
    (140.22, "xnor",
     "XNOR là đảo của XOR: đèn sáng khi hai công tắc giống nhau."),
    (146.14, "xnor_00",
     "Cả hai giống nhau: đèn sáng. Khác nhau thì tắt. "
     "Hai hàng còn lại cùng quy luật đó."),
    (155.50, "recap",
     "Tóm lại, bảy cổng là bảy cách thắp đèn Y. "
     "NOT đảo ngõ vào. AND cần cả hai là 1. OR cần ít nhất một là 1. "
     "NAND là đảo của AND, NOR là đảo của OR. "
     "XOR sáng khi hai ngõ khác nhau, XNOR sáng khi hai ngõ giống nhau. "
     "Và chỉ riêng NAND đã đủ dựng mọi cổng còn lại."),
]
