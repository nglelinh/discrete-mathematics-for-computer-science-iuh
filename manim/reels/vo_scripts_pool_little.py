# Lời dẫn tiếng Việt cho reel Little's Law: 10.000 người, 5 kết nối bận (09-05).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Mười nghìn người dùng. Đặt pool 200 cho chắc. P99 nhảy từ 12 lên 340 mili giây. Lớn hơn mà chậm hơn?"),
    (16.75, "think",
     "Phần lớn thời gian họ đang đọc màn hình. Trung bình 20 giây mới bấm một lần, không phải mười nghìn kết nối cùng lúc."),
    (32.65, "api",
     "Mười nghìn chia 20 giây: 500 request API mỗi giây. Đó là tốc độ thật sự đến máy chủ."),
    (48.35, "sql",
     "Mỗi request chạy hai câu SQL. Thông lượng xuống DB: 1.000 query mỗi giây. Đó là lambda."),
    (64.05, "hold",
     "Khi pool còn hợp lý, mỗi câu SQL mất 5 mili giây. Đó là W: thời gian một query nằm trong hệ thống."),
    (79.75, "little",
     "Định luật Little: L bằng lambda nhân W. Một nghìn nhân 0,005 ra đúng 5. Trung bình chỉ năm kết nối đang bận."),
    (95.65, "boom",
     "Năm ô vàng đang bận. Không phải hai trăm. Con số 10.000 người đã biến thành ảo giác kích thước pool."),
    (111.55, "hikari",
     "Công thức HikariCP: 8 lõi nhân 2, cộng 1 SSD, trần khoảng 17 kết nối cho cả máy chủ PostgreSQL. "
     "Hai trăm tiến trình không tạo thêm lõi, chỉ tranh CPU làm W phình ra."),
    (143.15, "moral",
     "Người dùng đồng thời đếm người. Lambda đếm query mỗi giây. Pool đếm kết nối đang bận. Ba thứ khác nhau."),
    (158.85, "puzzle",
     "Đố bạn: nếu mỗi người bấm một lần mỗi 10 giây, các thông số kia giữ nguyên, L bằng bao nhiêu? "
     "Viết số ở bình luận, mình sẽ đọc hết."),
]
