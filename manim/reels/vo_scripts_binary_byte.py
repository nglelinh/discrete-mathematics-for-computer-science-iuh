# Lời dẫn tiếng Việt cho reel cùng một byte, ba cách đọc (09-00).
# (start_sec, scene_key, narration)
BEATS = [
    (1.13, "hook",
     "Tám công tắc, tám bit. Đây là chữ A, số 65, hay một kênh màu đỏ?"),
    (16.60, "weights",
     "Mỗi vị trí mang một lũy thừa của 2. Từ trái sang: 128, 64, 32, 16, 8, 4, 2, 1."),
    (32.07, "bits",
     "Bật bit 64. Cộng vào tổng: 64. "
     "Bật bit 1. Tổng 64 cộng 1 bằng 65. Đó là số nguyên không dấu của byte này."),
    (62.80, "hex",
     "Gom bốn bit trái: 0100, tức 4. Một chữ hex cho một nibble. "
     "Bốn bit phải: 0001, tức 1. Ghép lại được 0x41. Hai chữ hex đúng một byte."),
    (93.73, "num",
     "Cách đọc một: số nguyên không dấu. Byte này là 65."),
    (109.00, "ascii",
     "Cách đọc hai: bảng mã ASCII. Cùng byte 0x41, ra chữ A."),
    (124.27, "red",
     "Cách đọc ba: kênh màu đỏ. 65 trên 255, khoảng một phần tư độ sáng."),
    (139.73, "moral",
     "Tám bit không thay đổi. Đổi cách diễn giải thì ra số, ra chữ, hay ra màu."),
    (155.40, "puzzle",
     "Đố bạn: byte 0x48, đọc theo ASCII, ra chữ nào? Viết chữ ở bình luận, mình sẽ đọc hết."),
]
