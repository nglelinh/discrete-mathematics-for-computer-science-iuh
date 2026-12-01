# Lời dẫn tiếng Việt cho reel đa thức trọng số mã chẵn lẻ, lỗi lọt lưới (11-05).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Gửi 000, kênh lật hai bit, nhận 011. Máy thấy một từ mã hợp lệ. Lỗi nào đã lọt?"),
    (16.75, "eight",
     "Tám chuỗi 3 bit, từ 000 đến 111. Mỗi chuỗi một số bit 1 — trọng số Hamming."),
    (32.25, "even",
     "Từ mã kiểm tra chẵn lẻ: giữ những chuỗi có số bit 1 chẵn. Bốn cái vàng, bốn cái lẻ bị loại."),
    (48.15, "weights",
     "000 không có bit 1, trọng số 0. Ba từ kia mỗi từ hai bit 1, trọng số 2. "
     "Đóng thành đa thức: W(x) bằng 1 cộng 3x bình."),
    (79.55, "flips",
     "Từ 000, lật đúng hai bit: đến 011, 101, hoặc 110. Cả ba vẫn là từ mã hợp lệ."),
    (95.45, "detect",
     "Lật đúng một bit ra chuỗi lẻ: máy phát hiện. Chỉ lật hai bit mới lọt, vì vẫn chẵn."),
    (111.15, "calc",
     "Xác suất lật đúng hai bit, bit còn lại đứng yên: 3 p bình nhân (1 trừ p). Với p bằng 0,01 ra khoảng 0,03%."),
    (127.05, "formula",
     "Cắm x bằng p trên (1 trừ p) vào W, trừ từ mã gốc, nhân (1 trừ p) mũ 3: ra đúng xác suất lọt lưới."),
    (142.95, "moral",
     "Không cần liệt kê từng lần khi mã dài. Đa thức trọng số gói mọi lối lọt vào vài hệ số."),
    (158.65, "puzzle",
     "Đố bạn: mã lặp chỉ gồm 000 và 111, đa thức trọng số là gì? "
     "Lật bao nhiêu bit thì lỗi lọt lưới? Viết ở bình luận, mình sẽ đọc hết."),
]
