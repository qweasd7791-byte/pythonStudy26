class Board:
    def __init__(self, title, content, writer):
        self.title = title      # 게시글 제목
        self.content = content  # 게시글 내용
        self.writer = writer    # 작성자

    def to_line(self):
        return f'{self.title} | {self.content}|{self.writer}'


    @classmethod
    def from_line(cls, line):
        title, content, writer = line.strip().split('|')
        return cls(title, content, writer)