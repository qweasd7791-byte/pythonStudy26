class Board:
    def __init__(self, title, content, writer):
        self.title = title
        self.content = content
        self.writer = writer

    def to_line(self):
        return f"{self.title},{self.content},{self.writer}\n"

    @classmethod
    def from_line(cls, line):
        t, c, w = line.strip().split(",")
        return cls(t, c, w)
