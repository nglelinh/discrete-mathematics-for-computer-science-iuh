# Lời dẫn tiếng Việt cho reel chữ ễ thành E1 BB 85, đọc nhầm ra á»… (09-01).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Tên Nguyễn hiện ra Nguyá»…n. Byte nào bị mất?"),
    (16.55, "letter",
     "Thủ phạm là chữ ễ: mã Unicode U+1EC5. Cùng một mã số, nhiều cách ghi thành byte."),
    (32.25, "range",
     "Vì 1EC5 nằm từ 0800 đến FFFF, UTF-8 dùng mẫu ba byte: 1110, rồi hai byte bắt đầu bằng 10."),
    (48.15, "bits",
     "Đổi 0x1EC5 sang nhị phân: mười sáu bit, bốn chữ số hex 1, E, C, 5."),
    (63.85, "split",
     "Không cắt theo chữ số hex. Cắt 4 bit, rồi 6, rồi 6 — vừa khít mẫu ba byte."),
    (79.55, "fill",
     "Điền vào mẫu: byte một là 1110 rồi bốn bit 0001. Hai byte sau: 10 rồi sáu bit còn lại. "
     "Đổi sang hex: E1, BB, 85."),
    (111.15, "latin",
     "Đọc nhầm Latin-1: mỗi byte một chữ. E1 là á, BB là », 85 là dấu chấm lửng."),
    (127.05, "boom",
     "Cùng dãy E1 BB 85. Đọc đúng ra ễ, đọc sai thành á»…. Không mất byte, sai bảng tra."),
    (142.95, "moral",
     "Unicode gán mã số cho từng chữ. UTF-8 ghi mã số thành byte. Hai đầu phải cùng một bảng."),
    (158.65, "puzzle",
     "Đố bạn: chữ é, mã U+00E9, UTF-8 ra hai byte nào? Nếu đọc nhầm Latin-1 thì hiện chữ gì? "
     "Viết ở bình luận, mình sẽ đọc hết."),
]
