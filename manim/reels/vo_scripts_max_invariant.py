# Lời dẫn tiếng Việt cho reel bất biến vòng lặp chứng minh hàm max (03-04).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Mảng bốn số. Viết hàm tìm max, chạy mười bộ test đều đúng. Đủ để tin luôn đúng?"),
    (16.65, "init",
     "Bắt đầu: m bằng A ở chỉ số 0, tức 4. Đó là max của đoạn chỉ có một phần tử."),
    (32.45, "inv",
     "Bất biến I(i): sau khi xét đến i trừ 1, m luôn là max của đoạn đã đi qua. I(1) đang đúng."),
    (48.45, "i1",
     "Xét 2. Hai có lớn hơn m bằng 4 không? Không. m giữ 4, vẫn là max của đoạn 4, 2."),
    (64.25, "i2",
     "Xét 7. Bảy lớn hơn 4: cập nhật m bằng 7. Bất biến vẫn đúng: 7 là max của 4, 2, 7."),
    (80.25, "i3",
     "Xét 1. Một không lớn hơn 7. m giữ 7, là max của cả bốn phần tử."),
    (96.05, "done",
     "Vòng lặp dừng khi i bằng n. Bất biến I(n) nói ngay: m là max của cả mảng. Không cần đoán."),
    (112.05, "three",
     "Ba việc: khởi tạo đúng, mỗi vòng bảo toàn bất biến, khi dừng suy ra kết quả. Đó là chứng minh cho mọi mảng."),
    (128.05, "moral",
     "Mười bộ test chỉ là mười điểm. Nếu đặt m bằng 0 từ đầu, trên mảng này I(1) đã sai, dù test toàn số dương vẫn ra 7."),
    (159.85, "puzzle",
     "Đố bạn: nếu khởi tạo m bằng 0 thay vì A[0], mảng nào làm ra kết quả sai? "
     "Viết một mảng ngắn ở bình luận, mình sẽ đọc hết."),
]
