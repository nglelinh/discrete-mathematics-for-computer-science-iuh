# Lời dẫn tiếng Việt cho reel Strassen, AlphaTensor và AlphaDev (14-05).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Nhân hai ma trận hai nhân hai, cách học ở trường. Mỗi ô kết quả là một hàng nhân một cột: hai phép nhân, một phép cộng. Bốn ô, vậy tổng cộng bao nhiêu phép nhân? Và liệu có thể bớt đi một phép không?'),
    (18.50, 'strassen',
     'Cách thường cần tám phép nhân. Năm 1969, Volker Strassen tìm ra một mẹo: tính bảy tích M1 tới M7 có vẻ kỳ quặc, rồi cộng trừ chúng lại là ra đủ bốn ô. Bảy phép nhân, đổi lại nhiều phép cộng hơn.'),
    (35.97, 'tree',
     'Vì sao bớt một phép nhân lại quan trọng? Chia ma trận lớn thành bốn khối rồi đệ quy. Mỗi tầng, cách thường tách ra tám nhánh, Strassen tách bảy. Sau mười tầng, với n bằng 1024, tám mũ mười là hơn một tỷ, bảy mũ mười chỉ gần ba trăm triệu.'),
    (53.43, 'exponent',
     'Trên thang log, số phép nhân là một đường thẳng, độ dốc chính là số mũ. Tám nhánh cho độ dốc 3, tức n mũ ba. Bảy nhánh cho độ dốc log hai của bảy, khoảng 2,807. Bớt một phép nhân nhỏ đã đổi cả bậc tiệm cận.'),
    (70.90, 'alphatensor',
     'Năm 2022, AlphaTensor của DeepMind biến việc này thành trò chơi. Mỗi nước đi gỡ bớt một mảnh của khối tensor, mỗi mảnh là một phép nhân. Với ma trận bốn nhân bốn trong số học mod 2, nó dọn sạch khối trong 47 nước, phá kỷ lục 49.'),
    (88.37, 'sort3',
     'Năm 2023, AlphaDev chơi trò tương tự với các lệnh hợp ngữ. Mục tiêu: sắp xếp ba số bằng ít lệnh nhất. Ba số chạy qua ba bộ so sánh, chỗ nào sai thứ tự thì đổi chỗ. AlphaDev tìm được chuỗi lệnh ngắn hơn của con người, và nó đã vào thư viện chuẩn của C++.'),
    (105.83, 'leaves',
     'Sắp xếp ba số vẫn là Theta của 1, Big O không hề thay đổi. Nhưng khi quicksort chia nhỏ một mảng lớn, các đoạn ngắn ở tầng lá được sắp bằng những hàm nhỏ như vậy. Hàm này được gọi hàng nghìn tỷ lần mỗi ngày, nên bớt một lệnh cũng đáng tiền.'),
    (123.30, 'verify',
     'Thuật toán do AI tìm ra có thể trông rất lạ, nên phải kiểm chứng tuyệt đối trước khi dùng. Với sort3, chỉ cần thử hết ba giai thừa, tức sáu thứ tự đầu vào. Cả sáu đều ra 1, 2, 3. Với nhân ma trận, kiểm bằng đại số tensor.'),
    (140.75, 'recipe',
     'Gom lại thành bốn bước. Một, mã hoá bài toán thành trò chơi có nước đi rời rạc. Hai, dùng học tăng cường và tìm kiếm cây để tìm chuỗi nước ngắn. Ba, kiểm chứng đúng tuyệt đối. Bốn, hiểu rõ mình cải thiện hằng số hay số mũ.'),
    (158.20, 'puzzle',
     'Tóm lại: bớt một phép nhân trong khối nhỏ có thể đổi cả số mũ, còn bớt một lệnh trong hàm nhỏ thì đổi hằng số. Đố bạn: năm 1976, Laderman nhân ma trận ba nhân ba bằng 23 phép nhân. Đệ quy theo khối ba nhân ba thì số mũ là bao nhiêu, và có thắng Strassen không?'),
]
