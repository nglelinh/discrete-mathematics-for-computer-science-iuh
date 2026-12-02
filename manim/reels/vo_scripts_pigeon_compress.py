# Lời dẫn tiếng Việt cho reel nguyên lý chuồng bồ câu trong nén dữ liệu và mã Hamming (08-03).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Một quảng cáo hứa hẹn: ứng dụng nén thần kỳ làm mọi tệp ngắn đi ít nhất một bit, rồi giải nén lại nguyên vẹn. Không cần cài thử. Chỉ cần đếm, nguyên lý chuồng bồ câu sẽ bác bỏ nó ngay.'),
    (18.52, 'tiny',
     'Thử với bản nhỏ trước. Có bốn tệp dài 2 bit. Các tệp ngắn hơn chỉ có ba: tệp rỗng, tệp 0 và tệp 1. Ghép từng tệp vào một mã ngắn hơn: ba tệp đầu vừa khít, tệp thứ tư buộc phải dùng lại một mã đã có.'),
    (35.98, 'count',
     'Với tệp 8 bit: có 2 mũ 8 bằng 256 tệp. Đếm mọi tệp ngắn hơn, từ 0 bit tới 7 bit: 1 cộng 2 cộng 4, tới 128, tổng là 2 mũ 8 trừ 1, bằng 255. Bồ câu nhiều hơn chuồng đúng một con.'),
    (53.45, 'collide',
     'Thử nhốt từng tệp vào một mã ngắn hơn khác nhau. Sau 255 tệp, mọi mã đã bị dùng. Tệp thứ 256 bắt buộc trùng mã với một tệp khác, và khi giải nén ta không thể biết nó là tệp nào. Ứng dụng thần kỳ là bất khả.'),
    (70.92, 'tradeoff',
     'Vậy ZIP hay Zstd làm gì? Chúng không nén được mọi tệp. Chúng cược vào cấu trúc: chuỗi lặp như mười sáu chữ a co lại còn vài byte. Đổi lại, tệp thật sự ngẫu nhiên bị phình thêm một chút, ít nhất là một bit cờ.'),
    (88.38, 'hamming',
     'Nguyên lý này cũng đặt trần cho mã sửa lỗi. Gói tin 7 bit có 128 chuỗi. Muốn sửa được một bit lỗi, mỗi từ mã cần giữ riêng cho mình chính nó cộng bảy chuỗi lệch một bit, tức tám chuỗi không được chồng lên nhau.'),
    (105.85, 'balls',
     'Tô màu vùng của cả mười sáu từ mã Hamming bảy bốn. Mỗi chuỗi 7 bit rơi vào đúng một vùng. 128 chia 8 bằng 16, bằng 2 mũ 4: bốn bit dữ liệu, ba bit kiểm tra.'),
    (123.32, 'perfect',
     'Xếp lại mỗi vùng thành một cột: từ mã ở trên, bảy hàng xóm bên dưới. Mười sáu cột lấp kín đúng 128 ô, không thừa một chuỗi nào. Hamming bảy bốn chạm đúng trần của cận đóng gói, nên được gọi là mã hoàn hảo.'),
    (140.78, 'rule',
     'Quy tắc chung: mọi thuật toán không mất mát là một đơn ánh, nên đòi tập đầu vào không lớn hơn tập đầu ra. Hễ đầu vào nhiều hơn, dù chỉ một phần tử, va chạm là bắt buộc. Câu hỏi đúng luôn là: hệ thống đang đánh đổi điều gì?'),
    (158.23, 'puzzle',
     'Đố bạn: gói tin chỉ dài 5 bit và cần sửa được một bit lỗi. Theo cận đóng gói, tối đa có bao nhiêu từ mã? Có thể có sáu từ mã không? Viết lập luận đếm của bạn ở bình luận nhé.'),
]
