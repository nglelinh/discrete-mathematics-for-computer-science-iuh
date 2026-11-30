"""Lời dẫn tiếng Việt cho reel majority_adder.py (bài 13-06).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình xem hàm đa số ba biến, như ba người bỏ phiếu. "
     "Đèn sáng khi có ít nhất hai phiếu bằng 1."),
    (7.35, "sim",
     "Ba công tắc X, Y, Z. Ba cổng AND, mỗi cổng một cặp phiếu: X Y, X Z, và Y Z. "
     "Hai cổng OR gom các cặp lại, thắp đèn M."),
    (17.40, "ex_000",
     "Không ai phiếu 1. Cả ba AND tắt, đèn đa số tắt."),
    (37.73, "ex_100",
     "Chỉ X phiếu 1. Một phiếu chưa đủ. Không cặp nào cùng 1, đèn vẫn tắt."),
    (58.07, "ex_110",
     "X và Y cùng 1: cặp X Y sáng. Đủ hai phiếu, đèn đa số sáng."),
    (82.60, "ex_101",
     "X và Z cùng 1: lần này cặp X Z sáng. Vẫn đủ hai phiếu, đèn sáng."),
    (105.13, "ex_111",
     "Cả ba phiếu 1: cả ba cặp đều sáng. Đèn vẫn sáng — đa số, không cần đủ cả ba."),
    (126.17, "reveal",
     "Đổi tên X, Y, Z thành A, B và nhớ vào Cin. Đèn chính là Cout của full adder. "
     "Cả ba bằng 1 thì nhớ ra bằng 1. Trước đó 1 cộng 1 cộng 0 cũng đã cho Cout bằng 1."),
    (138.67, "ha",
     "Còn half adder thì không có Cin. Tổng là XOR, nhớ là AND. "
     "Thử 1 cộng 1: đèn tổng tắt, đèn nhớ sáng, viết 10 nhị phân."),
    (153.25, "recap",
     "Tóm lại: hàm đa số bằng X Y cộng X Z cộng Y Z. "
     "Đúng bằng Cout của full adder khi ba ngõ là A, B và Cin. "
     "Half adder không có Cin: s bằng X XOR Y, c bằng X Y. Full adder lấy thêm majority làm bit nhớ ra."),
]
