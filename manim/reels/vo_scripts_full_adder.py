"""Lời dẫn tiếng Việt cho reel full_adder.py.

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình xem bộ cộng đầy đủ, tiếng Anh gọi là full adder."),
    (5.77, "hook",
     "Ba công tắc: A, B và nhớ vào Cin. Hai đèn: S là tổng, Cout là nhớ ra. "
     "Mạch gồm hai half adder và một cổng OR. Mình bật từng trường hợp, xem tín hiệu chạy."),
    (18.64, "sim",
     "HA 1 bên trái cộng A với B, ra tổng tạm S1 và nhớ C1. "
     "HA 2 bên phải cộng thêm Cin, ra đèn S. Hai nhớ gặp nhau ở cổng OR, ra đèn Cout."),
    (32.34, "ex_000",
     "Cả ba công tắc tắt. Tín hiệu 0 chạy qua cả hai half adder và cổng OR. Hai đèn đều tắt. 0 cộng 0 cộng 0 bằng 0."),
    (56.54, "ex_100",
     "Bật A lên 1, B và Cin vẫn 0. HA 1 cho tổng tạm bằng 1, không nhớ. "
     "HA 2 chuyển 1 ra đèn S, Cout tắt. 1 cộng 0 cộng 0 bằng 1, viết 01 nhị phân."),
    (82.94, "ex_101",
     "Giữ A bằng 1, bật thêm Cin. HA 1 vẫn không nhớ, tổng tạm bằng 1. "
     "Sang HA 2, S1 và Cin cùng là 1 nên AND nhớ, XOR cho đèn S tắt. "
     "OR bật đèn Cout. 1 cộng 0 cộng 1 bằng 2, viết 10 nhị phân."),
    (112.34, "ex_110",
     "Bây giờ A và B đều 1, Cin tắt. HA 1 đã nhớ, tổng tạm bằng 0. "
     "Cin bằng 0 nên HA 2 không nhớ thêm. Cout lấy nhớ từ HA 1. "
     "1 cộng 1 cộng 0 bằng 2, viết 10 nhị phân."),
    (141.74, "ex_111",
     "Cả ba công tắc đều 1. Đây là 1 cộng 1 cộng 1. "
     "HA 1 nhớ C1, tổng tạm bằng 0. HA 2 cộng thêm Cin, bật đèn S. "
     "OR nhận nhớ từ HA 1, bật đèn Cout. Kết quả 11 nhị phân, đúng bằng 3."),
    (177.29, "recap",
     "Tóm lại, sau khi xem mạch chạy: HA 1 cộng A với B, HA 2 cộng thêm Cin ra đèn S, "
     "hai nhớ gặp nhau ở OR ra đèn Cout. "
     "Viết gọn: S bằng A XOR B XOR Cin, Cout bằng A nhân B, cộng thêm A XOR B nhân Cin. "
     "Nối nhiều khối này sẽ thành bộ cộng lan truyền nhớ."),
]
