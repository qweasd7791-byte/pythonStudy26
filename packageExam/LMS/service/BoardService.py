import os
from LMS.domain.Board import Board

class BoardService:
    def __init__(self):
        self.boards = []
        self.load()

    def load(self):
        if not os.path.exists("boards.txt"):
            open("boards.txt", "w").close()
            return

        with open("boards.txt", "r", encoding="utf-8") as f:
            for line in f:
                self.boards.append(Board.from_line(line))

    def save(self):
        with open("boards.txt", "w", encoding="utf-8") as f:
            for b in self.boards:
                f.write(b.to_line())

    def add(self, writer):
        title = input("제목: ")
        content = input("내용: ")
        self.boards.append(Board(title, content, writer))
        self.save()
        print("게시글 등록 완료")

    def list(self):
        for b in self.boards:
            print(b.title, "/", b.writer)
