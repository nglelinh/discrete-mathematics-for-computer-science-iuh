# Lời dẫn tiếng Việt cho reel Myhill–Nerode, bảng điền và tối tiểu hóa DFA (18-11).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Đây là một ô-tô-mát năm trạng thái nhận các chuỗi nhị phân kết thúc bằng không một. Nhìn bảng chuyển, bạn có linh cảm là có trạng thái thừa, nhưng làm sao chắc chắn? Cần một tiêu chuẩn chính xác để biết hai trạng thái có thật sự làm cùng một việc hay không. Đó là định lý Myhill và Nerode.'),
    (18.50, 'suffix',
     'Hai chuỗi được coi là giống nhau nếu với mọi hậu tố z, ghép x với z và ghép y với z cùng thuộc hoặc cùng không thuộc ngôn ngữ. Chỉ cần một hậu tố làm chúng khác nhau là hai chuỗi phải rơi vào hai trạng thái khác nhau. Ví dụ rỗng, không, không một đôi một phân biệt được, nên cần ít nhất ba trạng thái.'),
    (35.97, 'table',
     'Thuật toán bảng điền bắt đầu bằng một bảng tam giác chứa mọi cặp trạng thái. Năm trạng thái cho mười cặp. Ban đầu mọi ô đều trống, nghĩa là chưa có bằng chứng nào phân biệt. Ta sẽ đánh dấu dần các cặp mà ta chứng minh được là khác nhau. Cặp nào đến cuối vẫn trống thì gộp được.'),
    (53.43, 'round1',
     'Vòng một: nếu một trạng thái chấp nhận còn trạng thái kia thì không, hậu tố rỗng đã phân biệt chúng. Trạng thái p bốn là trạng thái cuối duy nhất, nên bốn cặp có p bốn đều bị đánh dấu. Sáu cặp còn lại vẫn trống.'),
    (70.90, 'round2',
     'Vòng hai: xét cặp p hai và p không. Cùng đọc ký tự một, p hai đi tới p bốn còn p không đi tới p một. Cặp p bốn, p một đã bị đánh dấu, nghĩa là hậu tố một phân biệt được p hai và p không. Cứ thế, bốn cặp giữa nhóm p không, p một và nhóm p hai, p ba đều bị đánh dấu.'),
    (88.37, 'stop',
     'Vòng ba: cặp p một, p không đọc không đi tới p ba, p hai, còn đọc một đi tới p không, p một. Cả hai đều là cặp trống. Cặp p ba, p hai cũng vậy. Không có dấu mới nào nữa, thuật toán dừng. Hai ô còn trống nói rằng p không tương đương p một, và p hai tương đương p ba.'),
    (105.83, 'merge',
     'Gộp các trạng thái tương đương lại. Ta được ba lớp: p không cùng p một, p hai cùng p ba, và p bốn đứng một mình. Ba lớp này chính là ba chuỗi đại diện rỗng, không, và không một mà ta đã chứng minh đôi một phân biệt. Số lớp đúng bằng số trạng thái của ô-tô-mát tối tiểu.'),
    (123.30, 'min',
     'Vẽ lại ô-tô-mát sau khi gộp. Ba trạng thái, mỗi trạng thái là một lớp. Đây là ô-tô-mát tối tiểu của ngôn ngữ, và nó là duy nhất, chỉ khác tên trạng thái. Nhờ đó muốn biết hai ô-tô-mát có nhận cùng ngôn ngữ không, ta tối tiểu hoá cả hai rồi so sánh xem chúng có giống nhau hay không.'),
    (140.75, 'nonreg',
     'Dùng chính ý tưởng này cho ngôn ngữ không mũ n một mũ n. Với hai chuỗi không mũ i và không mũ j khác nhau, hậu tố một mũ i phân biệt được chúng: không mũ i một mũ i thuộc ngôn ngữ, còn không mũ j một mũ i thì không. Bảng điền sẽ không còn ô trống nào, dù mở rộng đến đâu. Vô hạn lớp, nên ngôn ngữ không chính quy.'),
    (158.20, 'puzzle',
     'Tóm lại: hai chuỗi thuộc hai lớp khác nhau khi có một hậu tố phân biệt chúng. Bảng điền đánh dấu các cặp phân biệt được rồi gộp các cặp còn trống. Số lớp bằng số trạng thái của ô-tô-mát tối tiểu, và vô hạn lớp nghĩa là không chính quy. Đố bạn: ngôn ngữ các chuỗi nhị phân có số bit một chẵn có bao nhiêu lớp tương đương?'),
]
