# Lời dẫn tiếng Việt cho reel GNN min-aggregation và Bellman-Ford, gợi ý CLRS (17-04).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Câu hỏi của hướng nghiên cứu suy luận thuật toán bằng mạng nơ-ron: một mạng đồ thị có thể tự học để chạy đường đi ngắn nhất như Dijkstra hay Bellman–Ford không? Để trả lời, ta soi vào một tầng của mạng, trên một đồ thị chỉ có ba đỉnh.'),
    (18.52, 'init',
     'Mỗi đỉnh giữ một con số, là khoảng cách tốt nhất đã biết từ đỉnh S. Lúc đầu S bằng không, vì đang đứng ở S, còn A và T chưa biết nên đặt bằng vô cùng. Đây là trạng thái ẩn của mạng ở tầng không.'),
    (35.98, 'message',
     'Bước một: mỗi cạnh gửi đi một thông điệp. Thông điệp bằng giá trị ở đầu cạnh cộng trọng số của cạnh. Từ S sang A gửi hai, từ S sang T gửi tám, còn từ A sang T gửi vô cùng cộng ba, vẫn là vô cùng.'),
    (53.45, 'layer1',
     'Bước hai: mỗi đỉnh gom các thông điệp đến nó bằng phép lấy nhỏ nhất. A chỉ nhận một thông điệp là hai nên A bằng hai. T nhận tám và vô cùng nên T bằng tám. Đó là tầng thứ nhất.'),
    (70.92, 'layer2',
     'Sang tầng hai, A đã biết giá trị hai, nên thông điệp từ A đến T là hai cộng ba bằng năm. T lấy nhỏ nhất của tám và năm, được năm. Đường đi hai bước thắng đường thẳng, đúng kết quả của Bellman–Ford.'),
    (88.38, 'formula',
     'Viết gọn lại: mỗi tầng mạng đồ thị cập nhật đỉnh bằng phép gom các thông điệp từ hàng xóm. Nếu chọn phép gom là lấy nhỏ nhất và thông điệp là giá trị cộng trọng số, thì một tầng chính là một vòng nới lỏng cạnh của Bellman–Ford.'),
    (105.85, 'aggregator',
     'Mỗi thuật toán cần một phép gom riêng. Đường đi ngắn nhất cần lấy nhỏ nhất. Duyệt theo chiều rộng chỉ cần biết có hay không, tức là lấy lớn nhất hoặc phép hoặc. Còn đếm số đường đi thì phải cộng. Chọn đúng phép gom là gợi ý cấu trúc cho mạng.'),
    (123.32, 'hints',
     'Bộ dữ liệu CLRS ba mươi không chỉ cho đáp án cuối. Nó còn cho các gợi ý trung gian, chính là từng hàng của bảng chạy tay này. Mạng được dạy khớp trạng thái ở mỗi tầng, nên học đúng các bước của thuật toán chứ không chỉ học thuộc đáp án.'),
    (140.77, 'ood',
     'Thử thách khó nhất là ngoài phân phối. Huấn luyện trên đồ thị mười sáu đỉnh, rồi thử trên đồ thị sáu mươi bốn hay một trăm hai mươi tám đỉnh, độ chính xác thường tụt mạnh. Vì vậy chưa thể nói mạng đã thật sự học được thuật toán.'),
    (158.22, 'puzzle',
     'Tóm lại: một tầng mạng với phép lấy nhỏ nhất là một vòng Bellman–Ford, gợi ý trung gian dạy từng bước, và khả năng tổng quát hóa sang đồ thị lớn mới là phép thử thật. Đố bạn: đường S, A, B, T mỗi cạnh một, thêm cạnh thẳng S đến T nặng năm. Cần ít nhất mấy tầng để T đúng?'),
]
