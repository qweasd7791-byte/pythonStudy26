class Score:
    def __init__(self, name, user_id, sub, score):
        self.name = name          # 이름
        self.user_id = user_id    # 학번
        self.sub = sub            # 과목
        self.score = score        # 점수

    def to_line(self):
        return f"{self.name} {self.user_id} {self.sub} {self.score}"


    @classmethod
    def from_line(cls, line):
        name, user_id, sub, score = line.strip().split("|")
        return cls(name, user_id, sub, score)

