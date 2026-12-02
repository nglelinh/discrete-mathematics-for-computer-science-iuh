# Lời dẫn tiếng Việt cho reel biểu thức chính quy: chứa 00 và không chứa 00 (18-07).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Có vô số chuỗi nhị phân, nhưng ta muốn mô tả riêng những chuỗi không có hai số không đứng cạnh nhau bằng một công thức ngắn. Không một không một không thì được, một không không một thì không. Công cụ để làm việc đó là biểu thức chính quy.'),
    (18.52, 'ops',
     'Biểu thức chính quy chỉ dùng ba toán tử. Dấu cộng là hợp, chọn một trong hai. Viết hai biểu thức cạnh nhau là nối đuôi. Dấu sao là lặp không, một, hai lần hay nhiều hơn. Từ những ký tự đơn lẻ, ba phép này đủ để xây mọi ngôn ngữ chính quy.'),
    (35.98, 'empty',
     'Hai ký hiệu hay bị nhầm. Tập rỗng không chứa chuỗi nào, nên nối với nó cho ra tập rỗng. Epsilon là một chuỗi, chuỗi rỗng, nên nối với nó thì giữ nguyên. Và lặp tập rỗng không lần vẫn cho ra chuỗi rỗng, nên tập rỗng sao bằng tập chỉ có epsilon.'),
    (53.45, 'has00',
     'Ví dụ đầu tiên: chuỗi có chứa hai số không liền nhau. Ta viết: tùy ý, rồi không không, rồi tùy ý. Dấu không cộng một sao đóng vai ký tự đại diện. Chuỗi một không không một tách được thành một, không không, một. Còn một không một không một không có chỗ nào tách như vậy.'),
    (70.92, 'idea',
     'Bài ngược lại: không chứa hai số không liền nhau. Mẹo là mỗi số không phải có số một đi liền sau nó. Vì vậy chuỗi cắt được thành các khối chỉ có hai loại: khối một, và khối không một. Riêng số không ở cuối chuỗi thì không cần khóa, nên thêm một lựa chọn không hoặc rỗng.'),
    (88.38, 'tile',
     'Biểu thức cuối cùng là: một hoặc không một, lặp nhiều lần, rồi tùy chọn một số không. Thử với không một một không một không: cắt thành không một, một, không một, rồi số không cuối cùng. Khớp hoàn toàn, đúng là chuỗi không có hai số không liền nhau.'),
    (105.85, 'fail',
     'Thử chuỗi một không không một. Số một đầu tiên là một khối. Số không kế tiếp cần một ngay sau, nhưng sau nó lại là số không. Nó cũng không thể là số không ở cuối, vì phía sau còn ký tự. Không có cách tách, nên biểu thức không khớp, đúng như mong muốn.'),
    (123.32, 'prec',
     'Thứ tự ưu tiên khi đọc biểu thức: ngoặc trước, rồi dấu sao, rồi nối đuôi, cuối cùng mới đến dấu cộng. Vì vậy a b sao cộng c nghĩa là: a nối với b sao, rồi hợp với c. Khác hẳn với a b cả khối rồi sao, hay a nối với b cộng c.'),
    (140.77, 'laws',
     'Vài đẳng thức bỏ túi giúp rút gọn. Lặp của lặp vẫn là lặp. Epsilon cộng R nối R sao bằng R sao. Và a sao b sao, lặp lại, bằng a cộng b, lặp lại. Còn R mũ cộng nghĩa là lặp ít nhất một lần, bằng R nối R sao.'),
    (158.22, 'puzzle',
     'Tóm lại: ba toán tử và ba loại nguyên tử xây được mọi biểu thức; muốn chứa thì bọc ký tự đại diện hai đầu; muốn không chứa thì khóa phía sau ký tự cấm. Đố bạn: viết biểu thức chính quy cho chuỗi nhị phân không chứa hai số một liền nhau.'),
]
