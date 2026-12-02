# Lời dẫn tiếng Việt cho reel LCG, băm, ISBN-10 và Luhn (15-04).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Máy tính chỉ làm đúng theo lệnh, nó không biết tung xúc xắc. Vậy những con số ngẫu nhiên trong game hay trong mô phỏng từ đâu ra? Câu trả lời nằm trên một chiếc đồng hồ chỉ có tám giờ, và phép chia lấy dư.'),
    (18.52, 'lcg',
     'Bộ sinh đồng dư tuyến tính: lấy số hiện tại, nhân 5, cộng 3, rồi lấy dư khi chia cho 8. Bắt đầu từ 1: ra 0, rồi 3, 2, 5, 4, 7, 6 và quay về 1. Cả tám giờ đều được ghé đúng một lần trước khi lặp lại.'),
    (35.98, 'bad',
     'Đổi số cộng thành 2 xem sao. Từ 1: ra 7, rồi 5, rồi 3, rồi về 1. Chỉ bốn giờ lẻ được ghé, các giờ chẵn bị bỏ quên mãi mãi. Một bộ sinh như vậy mà dùng cho game thì người chơi sẽ sớm nhận ra quy luật.'),
    (53.45, 'hull',
     'Khi nào thì đủ chu kỳ? Định lý Hull Dobell cho ba điều kiện. Số cộng c nguyên tố cùng nhau với m. a trừ 1 chia hết cho mọi ước nguyên tố của m. Và nếu 4 chia hết m thì 4 chia hết a trừ 1. Với c bằng 3, cả ba đều đạt; c bằng 2 hỏng ngay điều đầu.'),
    (70.92, 'hash',
     'Ứng dụng thứ hai: bảng băm, đặt khoá k vào ngăn k mod m. Các khoá 4, 8, 12 tới 24 đều là bội của 4. Với m bằng 8, chúng chỉ rơi vào hai ngăn 0 và 4, chồng chất lên nhau. Với m bằng 7, số nguyên tố, sáu khoá rơi vào sáu ngăn khác nhau.'),
    (88.38, 'isbn',
     'Ứng dụng thứ ba: mã sách ISBN mười chữ số. Nhân chữ số thứ i với i rồi cộng hết lại. Với mã 0 306 40615 2, tổng là 165, đúng bằng mười lăm nhân mười một. Chia hết cho 11 nghĩa là mã hợp lệ.'),
    (105.85, 'swap',
     'Giờ thử gõ nhầm, đảo chỗ hai chữ số kề nhau, 6 và 4. Tổng mới là 167, chia 11 dư 2, máy báo sai ngay. Độ lệch luôn bằng hiệu hai chữ số, nằm từ âm mười tới mười và khác không, nên không bao giờ chia hết cho số nguyên tố 11.'),
    (123.32, 'luhn',
     'Số thẻ ngân hàng dùng thuật toán Luhn. Đi từ phải sang, cứ cách một chữ số thì nhân đôi; nếu được số hai chữ số thì trừ 9. Cộng tất cả lại. Với dãy 7992 7398 713, tổng là 70, chia hết cho 10: dãy số hợp lệ.'),
    (140.77, 'rules',
     'Bốn nguyên tắc chọn công cụ. LCG đủ tốt cho game và mô phỏng, nhưng tuyệt đối không dùng cho mật khẩu hay khoá bí mật: nhìn lại dãy vừa rồi, bit cuối cứ lẻ, chẵn, lẻ, chẵn, đoán được ngay. Bảng băm thì chọn m nguyên tố, mã kiểm tra dùng modulo nguyên tố.'),
    (158.22, 'puzzle',
     'Tóm lại: một phép chia lấy dư sinh số giả ngẫu nhiên, rải khoá vào bảng băm và bắt lỗi gõ nhầm. Đố bạn: chạy x chuyển thành ba x cộng một, mod 8, bắt đầu từ 0. Chu kỳ dài bao nhiêu, và điều kiện Hull Dobell nào bị vi phạm?'),
]
