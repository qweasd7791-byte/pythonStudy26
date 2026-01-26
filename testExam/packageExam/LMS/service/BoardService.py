from packageExam.LMS.domain.Board import Board

class BoardService:
    def __init__(self):
        self.boards = []
        self.load()

    def load(self):
        with open("boards.txt", "r", encoding="utf-8") as f:
            for line in f:
                self.boards.append(Board.from_line(line))

    def save(self):
        with open("boards.txt", "w", encoding="utf-8") as f:
            for board in self.boards:
                f.write(board.to_line())


    def add(self):

        def logout(self):
            if self.session is None:
                print("로그인 후 이용 가능합니다. ")
                return


        title = input("제목: ")
        content = input("내용: ")
        writer = input("작성자: ")
        self.boards.append(Board(title, content, writer))
        self.save()
        print("게시글 작성완료")
