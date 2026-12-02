# Lời dẫn tiếng Việt cho reel GraphCast, lưới đa tỷ lệ và truyền thông điệp (12-05).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Năm 2023, mô hình GraphCast của Google DeepMind dự báo thời tiết mười ngày cho cả Trái Đất trong chưa tới một phút. Bí mật nằm ở lý thuyết đồ thị của chương 12: đỉnh, cạnh và đường đi.'),
    (18.52, 'grid',
     'Dữ liệu thời tiết đặt trên lưới kinh vĩ độ, mỗi ô một phần tư độ. Theo kinh độ có 1440 điểm, theo vĩ độ có 721 điểm. Nhân lại được hơn một triệu điểm lưới, mỗi điểm là một đỉnh của đồ thị.'),
    (35.98, 'poles',
     'Nhưng lưới kinh vĩ độ có một tật: các đường kinh tuyến chụm lại ở hai cực. Ô ở xích đạo rộng gần 28 ki lô mét, còn ô sát cực chỉ rộng hơn một trăm mét. Đỉnh bị dồn cục ở cực, rất phí.'),
    (53.45, 'ico',
     'Lời giải là một khối hai mươi mặt. Mười hai đỉnh. Chia mỗi tam giác thành bốn, đẩy đỉnh mới lên mặt cầu: 42 đỉnh, rồi 162, rồi 642. Chia tới cấp sáu được 40962 đỉnh phủ đều Trái Đất, không còn dồn ở cực.'),
    (70.92, 'g2m',
     'Muốn chuyển dữ liệu từ lưới kinh vĩ sang lưới mới, GraphCast dùng một đồ thị hai phía. Một phía là các điểm lưới cũ, phía kia là các đỉnh mesh. Cạnh chỉ nối điểm lưới với đỉnh mesh gần nó, không bao giờ nối hai điểm cùng phía.'),
    (88.38, 'mp',
     'Trên lưới mesh, mỗi tầng của mạng nơ-ron đồ thị cho mỗi đỉnh nghe hàng xóm sát bên. Một tầng, thông tin lan một bước. Hai tầng, hai bước. Ba tầng, ba bước, đúng như duyệt BFS từng lớp của chương này.'),
    (105.85, 'multi',
     'GraphCast còn chồng các lưới thô lên lưới mịn. Lưới thô cho thêm những cạnh dài, như đường cao tốc xuyên lục địa. Từ góc trái, chỉ đi cạnh ngắn phải mất tám bước mới phủ hết lưới; có cạnh dài, chỉ cần năm bước.'),
    (123.32, 'mem',
     'Lưới mesh rất thưa: mỗi đỉnh chỉ có khoảng mười hai hàng xóm. Nếu lưu bằng ma trận kề, cần một tỷ sáu trăm triệu ô, gần bảy gigabyte. Lưu bằng danh sách cạnh kiểu CSR chỉ khoảng bốn megabyte, nhỏ hơn hơn một nghìn sáu trăm lần.'),
    (140.78, 'roll',
     'Một lần chạy: Grid2Mesh, mười sáu bước truyền thông điệp trên mesh, rồi Mesh2Grid trả về lưới cũ. Kết quả là thời tiết sáu giờ sau. Lấy kết quả đó làm đầu vào, lặp bốn mươi lần là đủ mười ngày.'),
    (158.23, 'puzzle',
     'Tóm lại: hơn một triệu điểm lưới được dồn về bốn mươi nghìn đỉnh mesh qua đồ thị hai phía, rồi mười sáu tầng truyền thông điệp làm phần còn lại. Đố bạn: chia khối hai mươi mặt thêm một cấp nữa thì lưới có bao nhiêu đỉnh?'),
]
