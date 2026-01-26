from testExam.packageExam.LMS.domain.Member import Member

class MemberService:
    def __init__(self):
        self.member = []
        self.session = None
        self.load()

    def load(self):
        self.member = []
        with open("data/members.txt", "r",encoding="utf-8") as f:
            for line in f:
                self.member.append(Member.from_line(line))


    def save(self):
        with open("data/members.txt", "w",encoding="utf-8") as f:
            for member in self.member:
                f.write(member.to_line())


    def signup(self):
        name = input("이름: ")
        uid = input("아이디: ")
        pw = input("비밀번호: ")
        self.member.append(Member(name, uid, pw))
        self.save()


    def login(self):
        uid = input("아이디: ")
        pw = input("비밀번호: ")

        for member in self.member:
            if member.uid == uid and member.pw == pw:
                self.session = member
                print(f"{member.name}님 로그인 성공")

            else:
                print("다시 로그인해주세요.")


    def logout(self):
        if self.session is None:
            print("로그인이 필요합니다.")
            return

        self.session = None
        print("로그아웃 완료")


    def list(self):
        if self.session is None:
            print("로그인이 필요합니다.")
            return

        if self.session.role != "admin":
            print("관리자만 접근 가능합니다.")
            return

        print("\n[회원 목록]")
        print(f"{'아이디':10}|{'이름':10}|{'권한':10}|{'상태'}")

        for member in self.member:
            #status = "활성" if member.active else "비활성"
            print(f"{member.uid:10}{member.name:10}{member.role:10}")


    def modify(self):
        if self.session is None:
            print("로그인이 필요합니다.")
            return

        print("""
[회원 정보 수정]
1. 이름 변경
2. 아이디 변경
3. 비밀번호 변경
""")

        choice = input("번호 선택: ")
        if choice == "1":
            self.session.name = input("새 이름: ")
        if choice == "2":
            self.session.uid = input("새 아이디: ")
        if choice == "3":
            self.session.pw =input("새 비밀번호: ")

        else:
            print("잘못된 번호 선택")

        self.save()
        print("정보 수정 완료")


    def delete(self):
        if self.session is None:
            print("로그인이 필요합니다.")
            return

        confirm = input("정말 탈퇴하시겠습니까? (y/n): ")
        if confirm == "y":
            self.session.active = False
            self.load()
            self.save()
            print("탈퇴 완료")







