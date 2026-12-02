# Lời dẫn tiếng Việt cho reel quyết định được, RE và bài toán dừng bằng đường chéo hoá (18-13).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Mọi lập trình viên đều mơ một công cụ hoàn hảo: nạp vào chương trình P và đầu vào w, nó báo ngay P có chạy mãi không. Năm 1936 Turing chứng minh giấc mơ đó là bất khả thi, không phải vì máy còn chậm, mà vì chính logic tự quy chiếu. Hôm nay ta xem tận mắt phép chứng minh.'),
    (18.50, 'classes',
     'Hai lớp cần phân biệt. Ngôn ngữ quyết định được nếu có máy Turing luôn dừng và trả lời đúng sai. Ngôn ngữ đệ quy liệt kê, gọi tắt RE, chỉ cần dừng và chấp nhận khi chuỗi thuộc ngôn ngữ; nếu không thuộc thì máy có quyền chạy mãi. Mọi ngôn ngữ quyết định được đều RE, nhưng chiều ngược lại không đúng.'),
    (35.97, 'comp',
     'Một định lý đẹp: nếu cả ngôn ngữ L và phần bù của nó đều là RE thì L quyết định được. Lý do: chạy hai máy nhận dạng luân phiên từng bước. Chuỗi w hoặc thuộc L, hoặc thuộc phần bù, nên chắc chắn một trong hai máy sẽ dừng. Ai dừng trước thì ta có câu trả lời. Hãy nhớ định lý này, lát nữa ta sẽ dùng.'),
    (53.43, 'table',
     'Giả sử bộ soi H tồn tại. Lập một bảng vô hạn: mỗi hàng là một máy Turing, mỗi cột là mã của một máy, và ô giao là kết quả máy hàng chạy trên mã của máy cột: chấp nhận, từ chối, hoặc chạy mãi. Nhờ H, mọi ô trong bảng đều tra ra được. Ở đây ta chỉ vẽ góc năm nhân năm.'),
    (70.90, 'diag',
     'Chú ý đường chéo của bảng: ô hàng i cột i cho biết máy i làm gì khi nhận chính mã của nó. Đây là phép tự quy chiếu. Đọc dọc đường chéo ta được dãy chấp nhận, từ chối, chấp nhận, từ chối, chấp nhận. Cantor đã dùng đúng ý tưởng này để chứng minh có nhiều số thực hơn số tự nhiên.'),
    (88.37, 'flip',
     'Bây giờ dựng máy D. Với đầu vào là mã của máy M, D hỏi H xem M có chấp nhận chính mã của nó không, rồi cố tình làm ngược lại: H nói chấp nhận thì D từ chối, H nói từ chối thì D chấp nhận. Hàng của D là đường chéo bị lật. Nó khác hàng một ở cột một, khác hàng hai ở cột hai, và cứ thế, nên không trùng hàng nào.'),
    (105.83, 'paradox',
     'Khoảnh khắc sụp đổ: D cũng là một máy, nên cũng phải có một hàng trong bảng. Cho D chạy trên mã của chính nó. Nếu D chấp nhận, thì H đã báo chấp nhận, và D làm ngược nên phải từ chối. Nếu D từ chối, thì H báo từ chối, và D lại chấp nhận. Cả hai nhánh đều mâu thuẫn.'),
    (123.30, 'map',
     'Hệ quả: bài toán chấp nhận A T M, tức máy M có chấp nhận w không, nằm trong RE vì máy Turing phổ dụng chỉ việc mô phỏng. Nhưng nó không quyết định được, vì bằng chứng chéo hoá ở trên. Và phần bù của nó không thể là RE, nếu không theo định lý bù thì A T M đã quyết định được. Vậy hai bao hàm trong dãy đều chặt.'),
    (140.75, 'reduce',
     'Từ A T M, dùng phép quy giảm để chứng minh hàng loạt bài toán khác cũng bất khả quyết định. Nếu giải được bài toán dừng thì giải được A T M, mà điều đó không thể. Cùng một lập luận cho thấy không có công cụ tổng quát nào kiểm tra hai chương trình có tương đương không, hay một chương trình có mã độc không.'),
    (158.20, 'puzzle',
     'Tóm lại: quyết định được thật sự nhỏ hơn RE, và bằng phép chéo hoá, bài toán dừng không có thuật toán nào giải được cho mọi chương trình. Đố bạn: viết chương trình P đi tìm số chẵn lớn hơn hai mà không phải tổng của hai số nguyên tố, và dừng khi tìm thấy. Nếu bộ soi H tồn tại thì H áp dụng cho P sẽ giải được bài toán nổi tiếng nào?'),
]
