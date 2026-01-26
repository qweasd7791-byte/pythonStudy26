class Board:
    def __init__(self, title, writer):
        self.title = title
        self.writer = writer

    def to_line(self):
        return f"{self.title}|{self.writer}\n"

    @classmethod
    def from_line(cls, line):
        title, writer = line.strip().split("|")
        return cls(title, writer)
