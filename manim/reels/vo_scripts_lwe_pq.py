# Lời dẫn tiếng Việt cho reel mật mã hậu lượng tử và LWE (15-06).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Gần như mọi kết nối an toàn trên internet hôm nay khoá bằng RSA hoặc Diffie Hellman trên đường cong elliptic. Năm 1994, Peter Shor chỉ ra rằng một máy tính lượng tử đủ lớn sẽ phá được cả hai trong thời gian đa thức.'),
    (18.52, 'harvest',
     'Máy lượng tử đủ mạnh chưa có. Nhưng kẻ xấu có thể chép lại dữ liệu mã hoá ngay hôm nay, cất vào kho, rồi chờ mười hay mười lăm năm nữa mới mở. Hồ sơ bệnh án hay bí mật quốc gia vẫn còn giá trị lúc đó. Vì vậy phải đổi ổ khoá từ bây giờ.'),
    (35.98, 'gauss',
     'Thử ý tưởng mới với số nhỏ. Bí mật là cặp số s bằng 3 và 5, mọi phép tính lấy dư cho 17. Công khai hai phương trình tuyến tính. Lấy phương trình hai trừ hai lần phương trình một, ra s2 bằng 5, thế lại ra s1 bằng 3. Quá dễ.'),
    (53.45, 'noise',
     'Giờ cộng thêm một chút nhiễu: vế phải của phương trình một cộng 1, phương trình hai trừ 1. Kẻ tấn công làm y hệt, lấy phương trình hai trừ hai lần phương trình một, và ra s2 bằng 2. Sai hoàn toàn, vì phép trừ đã khuếch đại nhiễu và lấy dư làm nó lạc đi.'),
    (70.92, 'lattice',
     'Nhìn bằng hình: các phương trình tạo ra một mạng lưới điểm đều đặn. Không nhiễu, kết quả nằm đúng một điểm lưới. Có nhiễu, nó bị đẩy lệch ra một chút. Tìm lại điểm lưới gần nhất trong hai chiều thì nhìn là thấy, nhưng trong hàng trăm chiều thì không ai biết làm nhanh, kể cả máy lượng tử.'),
    (88.38, 'dims',
     'Ngoài đời, ví dụ hai chiều được phóng lên hàng trăm chiều. Chuẩn ML KEM có ba mức: 512, 768 và 1024 chiều, xếp từ các khối đa thức bậc 256. Phép tính trên đa thức được tăng tốc bằng NTT, họ hàng của biến đổi Fourier nhanh, nên chạy nhanh ngang đường cong elliptic.'),
    (105.85, 'nist',
     'Ngày 13 tháng 8 năm 2024, Viện Tiêu chuẩn và Công nghệ Mỹ ban hành ba chuẩn đầu tiên. FIPS 203 là ML KEM, từ Kyber, dùng để thoả thuận khoá. FIPS 204 là ML DSA, chữ ký dựa trên lưới. FIPS 205 là SLH DSA, chữ ký chỉ dựa trên hàm băm.'),
    (123.32, 'hybrid',
     'Trong lúc chuyển giao, trình duyệt và máy chủ dùng chế độ lai: chạy song song một trao đổi khoá cổ điển X25519 và một ML KEM, rồi băm cả hai kết quả thành một khoá phiên. Kẻ tấn công phải phá được cả hai mới đọc trộm được.'),
    (140.77, 'sizes',
     'Cái giá phải trả là kích thước. Khoá công khai X25519 chỉ 32 byte. RSA 2048 bit là 256 byte. Khoá ML KEM 768 dài 1184 byte, bản mã 1088 byte, gấp mấy chục lần. Giao thức mạng và phần cứng bảo mật phải được tối ưu lại.'),
    (158.22, 'puzzle',
     'Tóm lại: thêm một chút nhiễu nhỏ vào hệ phương trình tuyến tính modulo q là đủ biến bài toán dễ thành bài toán khó, kể cả với máy lượng tử. Đố bạn: q bằng 17, bí mật s bằng 1 và 4, vẫn hai hàng như cũ, nhiễu cộng 1 ở phương trình đầu. Khử Gauss ra s2 bằng bao nhiêu?'),
]
