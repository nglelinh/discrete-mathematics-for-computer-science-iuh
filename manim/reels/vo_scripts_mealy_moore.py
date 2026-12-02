# Lời dẫn tiếng Việt cho reel máy Mealy, máy Moore và bộ phát hiện chuỗi con 01 (18-06).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Đến giờ ô-tô-mát chỉ trả lời nhận hay không nhận. Máy Moore và máy Mealy thì có đầu ra ở mỗi bước. Ví dụ bộ phát hiện: đọc chuỗi nhị phân, phát ra một ngay khi vừa nhận xong chuỗi không một, còn lại phát ra không. Hai kiểu máy cùng làm việc này, nhưng khác nhau ở chỗ đầu ra gắn vào đâu.'),
    (18.52, 'mealy',
     'Máy Mealy ghi đầu ra ngay trên cạnh, theo dạng vào gạch chéo ra. Bộ phát hiện chỉ cần hai trạng thái. Ở q không, đọc không thì sang q một, đọc một thì ở lại. Ở q một, đọc không thì ở lại, còn đọc một thì phát ra một và quay về q không.'),
    (35.98, 'runmealy',
     'Chạy máy Mealy trên không một không một. Bắt đầu ở q không. Đọc không, ra không. Đọc một, ra một, về q không. Đọc không, ra không. Đọc một, ra một. Đầu ra là không một không một, dài đúng bốn, bằng độ dài đầu vào.'),
    (53.45, 'moore',
     'Máy Moore gắn đầu ra vào trạng thái, không vào cạnh. Cùng bài toán đó, bây giờ cần ba trạng thái. Q không và q một phát ra không. Riêng q hai chuyên phát ra một: đến được q hai nghĩa là vừa nhận xong không một.'),
    (70.92, 'runmoore',
     'Chạy máy Moore trên cùng đầu vào. Ngay khi chưa đọc gì, ở q không, máy đã phát ra một số không. Rồi lần lượt q một phát không, q hai phát một, q một phát không, q hai phát một. Đầu ra là không không một không một, dài năm: nhiều hơn đầu vào đúng một ký tự.'),
    (88.38, 'compare',
     'So sánh hai máy. Mealy cần ít trạng thái hơn, ở đây hai so với ba, và đầu ra dài bằng đầu vào. Mealy phản ứng ngay trong cùng chu kỳ, vì đầu ra phụ thuộc cả đầu vào hiện tại. Moore chậm hơn một chu kỳ, nhưng đầu ra chỉ phụ thuộc trạng thái nên ổn định, ít nhiễu.'),
    (105.85, 'm2m',
     'Đổi Moore sang Mealy rất dễ. Giữ nguyên các trạng thái. Trên mỗi cạnh từ p sang q, gắn đầu ra bằng đầu ra của trạng thái đích q. Ví dụ cạnh từ q một sang q hai, đích q hai phát một, nên cạnh mang nhãn một gạch chéo một. Ký tự khởi đầu của Moore thì bỏ qua.'),
    (123.32, 'mealy2moore',
     'Chiều ngược lại cần tách trạng thái. Nếu một trạng thái của Mealy nhận vào cả cạnh ra không lẫn cạnh ra một, ta nhân đôi nó: một bản phát không, một bản phát một. Ở đây q không bị tách đôi, q một chỉ nhận cạnh ra không nên giữ nguyên. Tổng cộng ba trạng thái, đúng như máy Moore.'),
    (140.77, 'hardware',
     'Trong thiết kế mạch số bằng Verilog hay FPGA, chọn Moore khi tín hiệu điều khiển nhạy với nhiễu, vì đầu ra đồng bộ hẳn theo xung đồng hồ. Chọn Mealy khi cần phản ứng ngay không trễ và muốn dùng ít flip-flop hơn, nhưng phải chú ý nhiễu từ đầu vào có thể lọt ra đầu ra.'),
    (158.22, 'puzzle',
     'Tóm lại: Mealy gắn đầu ra trên cạnh, dài bằng đầu vào và ít trạng thái; Moore gắn đầu ra trên trạng thái và dài hơn một ký tự; hai kiểu chuyển đổi được cho nhau. Đố bạn: cho máy Mealy phát hiện không một ở trên chạy với đầu vào không một một không một. Đầu ra là chuỗi nào?'),
]
