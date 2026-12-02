# Lời dẫn tiếng Việt cho reel ma trận kề, danh sách kề và A bình phương (12-02).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Đây là một đồ thị nhỏ: bốn đỉnh 0, 1, 2, 3 và bốn cạnh. Máy tính không nhìn thấy hình vẽ, nó chỉ có những ô nhớ. Vậy ta cất đồ thị này vào RAM như thế nào cho gọn và tra cho nhanh?'),
    (18.52, 'matrix',
     'Cách thứ nhất là ma trận kề: một bảng bốn nhân bốn, mười sáu ô, ban đầu toàn số không. Mỗi cạnh u nối v bật hai ô thành một, ô hàng u cột v và ô hàng v cột u, vì đồ thị vô hướng nên bảng đối xứng.'),
    (35.98, 'lookup',
     'Muốn biết đỉnh 1 và đỉnh 3 có nối nhau không? Nhảy thẳng tới hàng 1 cột 3, đọc ra số không. Một phép đọc, độ phức tạp O của 1. Cộng cả hàng 2 lại được 3, đúng bằng bậc của đỉnh 2.'),
    (53.45, 'list',
     'Cách thứ hai là danh sách kề: mỗi đỉnh chỉ giữ danh sách hàng xóm của mình. Đi qua từng cạnh, ta thêm v vào danh sách của u và thêm u vào danh sách của v. Tổng cộng tám phần tử, đúng bằng hai lần số cạnh.'),
    (70.92, 'scan',
     'Giờ hỏi ngược lại: đỉnh 3 có những hàng xóm nào? Với ma trận, ta phải quét hết cả hàng, bốn ô, dù chỉ một ô là số một. Với danh sách kề, ta đọc đúng một phần tử. Đồ thị càng thưa, danh sách càng thắng.'),
    (88.38, 'a2diag',
     'Phép màu của ma trận: nhân A với chính nó. Ô hàng 2 cột 2 của A bình phương lấy hàng 2 nhân với cột 2, được 3. Số 3 này đếm số đường đi dài hai bước từ 2 quay về 2: qua 0, qua 1, hoặc qua 3.'),
    (105.85, 'a2off',
     'Thử ô hàng 0 cột 3. Hàng 0 nhân cột 3 chỉ có một tích khác không, ở vị trí đỉnh 2. Kết quả bằng 1: có đúng một đường đi dài hai bước từ 0 tới 3, đó là 0 sang 2 rồi sang 3.'),
    (123.32, 'scale',
     'Phóng lên quy mô thật: một trăm nghìn đỉnh, mỗi đỉnh khoảng mười hàng xóm. Ma trận cần mười tỷ ô, khoảng mười gigabyte, và gần như toàn số không. Danh sách kề chỉ cần bốn megabyte, nhỏ hơn hai nghìn năm trăm lần.'),
    (140.77, 'csr',
     'Đồ thị khổng lồ như đồ thị web còn được ép gọn hơn nữa, gọi là CSR. Hai mảng phẳng: mảng offset cho biết danh sách của mỗi đỉnh bắt đầu ở đâu, mảng hàng xóm nằm liền nhau trong RAM. Hàng xóm của đỉnh 2 là đoạn từ vị trí 4 tới 7.'),
    (158.22, 'puzzle',
     'Tóm lại: ma trận kề tốn bình phương số đỉnh ô nhớ nhưng tra cạnh tức thì; danh sách kề tốn tỉ lệ với số đỉnh cộng số cạnh. Đố bạn: trên đồ thị vừa rồi, ô hàng 0 cột 1 của A bình phương bằng bao nhiêu, và đó là những đường đi nào?'),
]
