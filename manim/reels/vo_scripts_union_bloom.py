# Lời dẫn tiếng Việt cho reel UNION vs UNION ALL và Bloom filter 8 bit (09-11).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Bốn mươi tám nghìn địa chỉ duy nhất, nhưng dịch vụ gửi thư báo sáu mươi mốt nghìn người nhận. Thừa ra từ đâu?"),
    (16.88, "sets",
     "Tập A: khách mở app, 101, 102, 103. Tập B: khách đã mua, 102, 103, 104. Hai người nằm ở cả hai tập."),
    (32.72, "union",
     "UNION là phép hợp tập. 102 và 103 chỉ còn một lần. Bốn địa chỉ, mỗi người một thư."),
    (48.55, "bag",
     "UNION ALL là hợp đa tập, giữ bản sao. Sáu thư. Khách 102 và 103 bị gửi hai lần."),
    (64.38, "except",
     "A trừ B: chỉ còn 101. Người mở app nhưng chưa mua. Ba phép: hợp, hợp đa tập, hiệu — ba câu trả lời khác nhau."),
    (80.22, "bloom",
     "Khi RAM không đủ lưu cả tập, Bloom filter chỉ giữ một dãy bit. Tám ô, hai hàm băm. "
     "Chèn an: bật bit 1 và 5. Chèn binh: bật bit 3, bit 5 đã sáng sẵn."),
    (111.98, "chi",
     "Hỏi chi, hàm băm ra bit 1 và 6. Bit 1 đang sáng, nhưng bit 6 còn 0. Chắc chắn chi chưa từng được chèn. Không có âm tính giả."),
    (127.82, "fp",
     "Hỏi dung, ra bit 1 và 3. Cả hai đã được an và binh bật sẵn. Bộ lọc báo có thể có, dù dung chưa từng được chèn."),
    (143.65, "moral",
     "Gửi thông báo cho người dùng duy nhất phải là phép hợp tập. Bloom không bao giờ bỏ sót phần tử thật, chỉ có thể báo nhầm là đã có."),
    (159.48, "puzzle",
     "Đố bạn: nếu chèn thêm em, hàm băm ra bit 6 và 7, rồi hỏi lại chi ở bit 1 và 6: chắc chắn không, hay chỉ là có thể có? "
     "Viết câu trả lời ở bình luận, mình sẽ đọc hết."),
]
