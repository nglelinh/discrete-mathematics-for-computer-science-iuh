# Lời dẫn tiếng Việt cho reel quên htons, cổng 80 thành 20480 (09-02).
# (start_sec, scene_key, narration)
BEATS = [
    (1.13, "hook",
     "Gửi cổng 80. Máy nhận lại thấy cổng 20480. Byte nào đứng trước?"),
    (16.60, "split",
     "80 viết hex là 0x0050. Byte cao 00, byte thấp 50. Chỉ hai byte, chưa xếp vào RAM."),
    (32.27, "ram",
     "Hai ô nhớ liền nhau. Trên máy PC, little-endian: byte thấp đứng ở địa chỉ nhỏ hơn. "
     "Ô 1000 nhận byte thấp: 50. Ô 1001 nhận byte cao: 00. Hex dump ra 50 00 — trông ngược với cách viết trên giấy."),
    (78.27, "boom",
     "Trên mạng, quy ước là big-endian: byte đứng trước là byte cao. "
     "Đọc 50 rồi 00 thành 0x5000, tức 20480. Cổng 80 biến thành cổng 20480."),
    (109.20, "why",
     "Không phải sai phép tính. Chỉ quên htons: đổi little-endian của máy sang big-endian của mạng."),
    (125.07, "fix",
     "Đổi thứ tự trước khi gửi: ô 1000 là 00, ô 1001 là 50. Máy nhận đọc 0x0050, đúng cổng 80."),
    (141.13, "moral",
     "Quy ước mạng là big-endian, giống cách viết trên giấy. Cùng hai byte, đổi chỗ là đổi số."),
    (156.80, "puzzle",
     "Đố bạn: số 0x1234 lưu little-endian, hex dump ra 12 34 hay 34 12? "
     "Viết dãy byte ở bình luận, mình sẽ đọc hết."),
]
