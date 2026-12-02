# Lời dẫn tiếng Việt cho reel ε-NFA, bao đóng epsilon và khử cung ε (18-04).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Trong ô-tô-mát ε-NFA, có những mũi tên gắn nhãn epsilon: máy được phép nhảy qua mũi tên đó mà không đọc ký tự nào. Với bốn trạng thái này, sau khi đọc một chữ a, máy có thể đang ở những trạng thái nào? Ta cần một công cụ gọi là bao đóng epsilon.'),
    (18.52, 'eps',
     'Hàm chuyển được mở rộng: ngoài ký tự của bảng chữ cái, còn cho phép nhãn epsilon. Đi qua cung epsilon thì không tốn ký tự đầu vào, và có thể đi liên tiếp nhiều cung như vậy. Ví dụ từ q không, đi tới q một, rồi tới q hai mà chưa đọc gì.'),
    (35.98, 'eclose',
     'Bao đóng epsilon của một trạng thái là tập mọi trạng thái đến được chỉ bằng không, một, hai bước epsilon. Luôn chứa chính nó. Từ q không ta đến q không, q một, q hai. Từ q một là q một và q hai. Từ q hai chỉ có chính nó. Từ q ba là q ba và q hai.'),
    (53.45, 'dfs',
     'Tính bao đóng bằng tìm kiếm theo chiều sâu, chỉ đi theo cung epsilon. Bắt đầu ở q không, thăm q một, rồi q hai. Cạnh từ q một sang q ba mang nhãn a nên bị bỏ qua. Kết quả q không, q một, q hai, đúng như bảng.'),
    (70.92, 'start',
     'Điểm xuất phát không phải chỉ q không. Trước khi đọc ký tự đầu tiên, máy đã có thể nhảy sang q một và q hai. Vậy tập trạng thái ban đầu là bao đóng của q không, gồm ba trạng thái. Quên bước này là lỗi rất hay gặp.'),
    (88.38, 'sandwich',
     'Bây giờ đọc chữ a. Từ mỗi trạng thái đang sống, đi theo mũi tên a. Từ q không không có gì, từ q một sang q ba, từ q hai quay về q hai. Hợp lại là q hai và q ba. Sau đó lại lấy bao đóng epsilon, như miếng bánh mì kẹp hai phía.'),
    (105.85, 'second',
     'Lấy bao đóng lần hai: từ q hai chỉ có chính nó, từ q ba còn đi thêm được sang q hai. Hợp lại vẫn là q hai và q ba, không có gì mới. Vậy sau khi đọc a, máy có thể đang ở q hai hoặc q ba.'),
    (123.32, 'empty',
     'Một hệ quả: chuỗi rỗng. Nếu q hai là trạng thái chấp nhận, thì từ q không máy nhảy được tới q hai mà không đọc gì, nên chuỗi rỗng được nhận. Điều kiện tổng quát: bao đóng của q không giao với tập chấp nhận phải khác rỗng.'),
    (140.77, 'remove',
     'Muốn bỏ hẳn cung epsilon, gộp bao đóng vào hàm chuyển: chuyển mới của q khi đọc a là bao đóng của chuyển từ bao đóng của q. Trạng thái chấp nhận mới là những trạng thái có bao đóng chạm tập chấp nhận. Bảng bên cho đúng một NFA thường, không còn cung epsilon.'),
    (158.22, 'puzzle',
     'Tóm lại: bao đóng epsilon gom mọi nơi đến được chỉ bằng cung epsilon; đọc ký tự là đi theo mũi tên rồi lấy bao đóng lần nữa; từ đó đổi ε-NFA thành NFA thường rồi thành DFA. Đố bạn: thêm một cung epsilon từ q hai về q không. Bao đóng của q ba có mấy phần tử?'),
]
