from packageExam.LMS.domain.Score import Score


class ScoreService:
    def __init__(self):
        self.score = []
        self.load()


    def load(self):
        self.score = []
        with open("data/score.txt", "r", encoding="utf-8") as f:
            for line in f:
                self.score.append(Score.from_line(line))



    def save(self):
        with open("data/score.txt", "w", encoding="utf-8") as f:
            for score in self.score:
                f.write(score.to_line())

    def add(self):

        def logout(self):
            if self.session is admin:
                print("")
                return


        name = input("학생 이름: ")
        sub = input("과목: ")
        score = input("점수: ")
        self.score.append(Score(name,sub,score))
        self.save()
        print("성적 등록 완료")



