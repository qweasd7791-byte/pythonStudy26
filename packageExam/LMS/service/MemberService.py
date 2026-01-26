from LMS.domain.Member import Member


class MemberService:
    def __init__(self):
        self.members = []
        self.session = None
        self.load()

    def load(self):
        self.members = []
        #try:
        with open("data/member.txt", "r", encoding="utf-8") as f:
            for line in f:
                self.members.append(Member.from_line(line))
        # except:
        #     pass

    def save(self):
        with open("data/member.txt", "w", encoding="utf-8") as f:
            for m in self.members:
                f.write(m.to_line())

    def signup(self):
        uid = input("아이디: ")
        pw = input("비밀번호: ")
        name = input("이름: ")
        self.members.append(Member(uid, pw, name))
        self.save()
        print("회원가입 완료")

    def login(self):
        uid = input("아이디: ")
        pw = input("비밀번호: ")
        for m in self.members:
            if m.uid == uid and m.pw == pw:
                self.session = m
                print(f"{m.name}님 로그인 성공")
                return
        print("로그인 실패")

    def logout(self):
        self.session = None
        print("로그아웃 완료")
