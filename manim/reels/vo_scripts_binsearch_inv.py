# Lời dẫn tiếng Việt cho reel tìm kiếm nhị phân và bất biến vòng lặp (14-01).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Tám thẻ số úp xuống, đã xếp tăng dần từ trái sang phải. Ta cần tìm số 23. Mỗi lần chỉ được lật một thẻ. Hỏi: phải lật ít nhất bao nhiêu thẻ mới chắc chắn tìm ra?'),
    (18.52, 'linear',
     'Cách ngây thơ nhất là lật từ trái sang phải: 3, 7, 11, 15, 19, rồi 23. Mất sáu lần so sánh. Với một tỷ thẻ, trường hợp xấu nhất là một tỷ lần. Ta chưa dùng tới chuyện các thẻ đã được xếp thứ tự.'),
    (35.98, 'inv',
     'Tìm kiếm nhị phân giữ một lời hứa gọi là bất biến vòng lặp: nếu 23 có trong mảng, nó chắc chắn nằm giữa hai chỉ số L và R. Ban đầu L bằng 0, R bằng 7, cả mảng, nên lời hứa hiển nhiên đúng.'),
    (53.45, 'step1',
     'Bước một: lật thẻ ở giữa, chỉ số 3, được 15. 15 nhỏ hơn 23, mà mảng tăng dần, nên mọi thẻ bên trái 15 đều nhỏ hơn 23. Loại hết nửa trái trong một lần, đặt L bằng 4. Lời hứa vẫn giữ nguyên.'),
    (70.92, 'step2',
     'Bước hai: giữa đoạn từ 4 tới 7 là chỉ số 5. Lật ra 23, đúng số cần tìm. Chỉ hai lần so sánh, so với sáu lần của cách lật lần lượt. Mỗi lần lật, ta vứt đi một nửa số thẻ còn nghi ngờ.'),
    (88.38, 'halt',
     'Làm sao chắc vòng lặp không chạy mãi? Nhìn độ dài đoạn R trừ L cộng 1: tám, bốn, hai, một. Đó là một số nguyên dương giảm ngặt sau mỗi bước, mà số nguyên dương không thể giảm mãi. Vòng lặp chắc chắn dừng.'),
    (105.85, 'pre',
     'Bất biến dựa trên một tiền điều kiện: mảng phải được sắp xếp. Xáo trộn các thẻ rồi tìm số 7. Lật thẻ giữa được 23, lớn hơn 7, ta vứt nửa phải, nhưng số 7 lại nằm ở nửa phải. Code không báo lỗi, chỉ lặng lẽ trả sai.'),
    (123.32, 'billion',
     'Giờ phóng lên một tỷ thẻ đã sắp xếp. Mỗi bước, đoạn còn nghi ngờ co lại một nửa: năm trăm triệu, hai trăm năm mươi triệu, rồi cứ thế. Chỉ sau ba mươi bước là còn đúng một thẻ. Ba mươi, so với một tỷ.'),
    (140.77, 'edge',
     'Một lỗi kinh điển: viết while L nhỏ hơn R thay vì nhỏ hơn hoặc bằng. Tìm 42, thẻ cuối cùng. L nhảy lên 4, rồi 6, rồi 7. Lúc này L bằng R, vòng lặp thoát mà chưa hề lật thẻ 7. Bất biến giúp ta thấy chỗ sai.'),
    (158.22, 'puzzle',
     'Tóm lại: tiền điều kiện là mảng đã sắp xếp, bất biến giữ đáp án trong đoạn L R, và độ dài đoạn giảm ngặt nên thuật toán dừng sau khoảng log hai của n bước. Đố bạn: tìm số 8 trong mảng này. Những chỉ số mid nào được xét, và cuối cùng L, R bằng bao nhiêu?'),
]
