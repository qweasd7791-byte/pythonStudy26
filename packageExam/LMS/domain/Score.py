class Score:
    def __init__(self, name, sub, score):
        self.name = name
        self.sub = sub
        self.score = score

    def to_line(self):
        return f"{self.name},{self.sub},{self.score}\n"

    @classmethod
    def from_line(cls, line):
        n, s, s = line.strip().split("|")
        return cls(n, s, s)
