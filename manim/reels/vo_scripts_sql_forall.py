# Lời dẫn tiếng Việt cho reel ∀ môn bắt buộc / NOT EXISTS (02-04).
# (start_sec, scene_key, narration)
BEATS = [
    (1.13, "hook",
     "Hai sinh viên, hai môn bắt buộc. Ai đã học đủ mọi môn?"),
    (16.47, "enroll_an",
     "An đăng ký CS101. An đăng ký CS102."),
    (44.87, "enroll_binh",
     "Bình chỉ đăng ký CS101. Ô CS102 còn trống."),
    (59.87, "forall",
     "Cần mọi môn bắt buộc đều có trong bảng đăng ký. "
     "Với mọi c thuộc Required, Enrolled của s và c."),
    (75.47, "an",
     "An: CS101 có, CS102 có. Tập môn thiếu là rỗng. "
     "Không tồn tại môn bắt buộc mà An chưa học. Chọn An."),
    (106.13, "binh",
     "Bình: CS101 có, nhưng CS102 trống. Tập môn thiếu khác rỗng. "
     "Tồn tại môn bắt buộc Bình chưa học. Loại Bình."),
    (137.07, "demorgan",
     "Với mọi môn đã học, viết lại: không tồn tại môn bắt buộc mà chưa học. "
     "Đó là NOT EXISTS trong SQL."),
    (153.07, "puzzle",
     "Đố bạn: nếu thêm CS103 vào danh sách bắt buộc, An còn được chọn không? "
     "Viết có hoặc không ở bình luận, mình sẽ đọc hết."),
]
