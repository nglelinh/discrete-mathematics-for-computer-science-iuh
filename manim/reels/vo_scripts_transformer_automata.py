# Lời dẫn tiếng Việt cho reel Transformer và ô-tô-mát: PARITY, chuỗi suy nghĩ, giải mã ràng buộc (18-15).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Một câu hỏi hấp dẫn thời mô hình ngôn ngữ lớn: nếu một mạng Transformer có độ sâu cố định và số học hữu hạn, nó thật sự biết tính toán như máy Turing, hay chỉ là một máy trạng thái hữu hạn khổng lồ? Các nghiên cứu từ hai nghìn không trăm hai mươi hai dùng chính công cụ của Chương mười tám để đo trần năng lực này.'),
    (18.50, 'parity',
     'Xét bài toán parity: chuỗi nhị phân có số bit một chẵn hay không. Ô-tô-mát chỉ cần hai trạng thái, chẵn và lẻ. Đọc bit một thì đổi trạng thái, đọc bit không thì giữ nguyên. Cứ mỗi bit, máy nhớ đúng một điều: số bit một đến giờ chẵn hay lẻ. Hàng chữ bên dưới ghi lại trạng thái sau từng bit.'),
    (35.97, 'const',
     'Điểm mạnh của ô-tô-mát: chuỗi dài mười bit hay mười nghìn bit đều dùng đúng hai trạng thái và đúng một trăm phần trăm. Bộ nhớ không phụ thuộc độ dài, vì máy xử lý tuần tự và chỉ cần nhớ kết quả hiện tại. Hãy giữ ý này, vì Transformer xử lý rất khác.'),
    (53.43, 'onepass',
     'Transformer một lượt không sinh token trung gian thì khác hẳn. Để trả lời chẵn hay lẻ, các lớp attention phải tổng hợp đồng thời tất cả n vị trí chỉ qua vài tầng cộng trọng số dấu phẩy động. Về mặt lý thuyết, đó là mạch song song độ sâu hằng số, thuộc lớp T C không, nên bài toán chuỗi tuần tự như parity là điểm yếu.'),
    (70.90, 'length',
     'Hậu quả là khả năng khái quát theo độ dài. Huấn luyện ở độ dài tối đa hai mươi bit thì đạt gần như tuyệt đối. Nhưng thử ở một trăm bit, sai số cộng dồn làm mô hình rơi về mức năm mươi phần trăm, tương đương tung đồng xu. Số liệu này là minh hoạ theo bài học, không phải kết quả của một mô hình cụ thể.'),
    (88.37, 'cot',
     'Bật chuỗi suy nghĩ thì mọi thứ đổi khác. Mô hình viết ra trạng thái tích luỹ sau từng bit: không, một, một, không. Mỗi token nháp chỉ phụ thuộc token nháp trước và một bit hiện tại, đó chính là hàm chuyển delta của ô-tô-mát hai trạng thái, được chạy ngay trên băng văn bản. Ngữ cảnh đóng vai trò băng đọc ghi của máy Turing.'),
    (107.42, 'cotchart',
     'So sánh hai chế độ. Không có chuỗi suy nghĩ, độ chính xác sụp xuống năm mươi phần trăm khi chuỗi dài. Có chuỗi suy nghĩ, mô hình đi từng bước như ô-tô-mát, và độ chính xác giữ nguyên một trăm phần trăm ngay cả với chuỗi dài hơn nhiều lúc huấn luyện. Khả năng tính toán tăng vì có băng nháp, không phải vì mô hình to hơn.'),
    (124.88, 'constrain',
     'Ứng dụng thực tế: ép mô hình xuất đúng định dạng, chẳng hạn một số hợp lệ trong JSON. Người ta biên dịch biểu thức chính quy thành DFA, rồi ở mỗi bước sinh token chỉ giữ lại các token mà DFA cho phép đi tiếp. Sau chữ số thì chữ cái bị che. Sau dấu chấm thì không được thêm dấu chấm thứ hai. Kết quả luôn là một chuỗi hợp lệ.'),
    (142.33, 'survey',
     'Cần thận trọng khi trích dẫn. Khảo sát của Strobl, Merrill, Weiss, Chiang và Angluin năm hai nghìn không trăm hai mươi tư cho thấy các kết quả nghe như mâu thuẫn vì mỗi bài giả định khác nhau: kiểu chú ý, độ chính xác số học, encoder hay decoder. Mô hình chỉ có encoder thường nằm trong mạch nhỏ, còn decoder có chuỗi suy nghĩ mô phỏng được lớp máy mạnh hơn.'),
    (159.78, 'puzzle',
     'Tóm lại: Transformer một lượt gần với mạch song song nông nên khó theo dõi trạng thái tuần tự, chuỗi suy nghĩ biến văn bản thành băng nháp chạy hàm chuyển của ô-tô-mát, và giải mã có ràng buộc dùng DFA để ép đúng định dạng. Đố bạn: nếu cho phép số token nháp không giới hạn, mô hình tương ứng với loại máy nào trong Chương mười tám?'),
]
