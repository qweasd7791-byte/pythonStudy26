import os
from packageExam.LMS.domain.Score import Score

class ScoreService:
    def __init__(self):
        self.scores = []
        self.load()

    def load(self):
        if not os.path.exists("scores.txt"):
            open("scores.txt", "w").close()
            return

        with open("scores.txt", "r", encoding="utf-8") as f:
            for line in f:
                self.scores.append(Score.from_line(line))

    def save(self):
        with open("scores.txt", "w", encoding="utf-8") as f:
            for s in self.scores:
                f.write(s.to_line())

    def add(self):
        n = input("이름: ")
        sid = input("학번: ")
        sub = input("과목: ")
        sc = input("점수: ")
        self.scores.append(Score(n, sid, sub, sc))
        self.save()
        print("성적 등록 완료")
