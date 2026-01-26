import os # 파일/폴더 같은 운영체제 기능을 쓰기 위한 도구 상자 -> 파일이 존재하는지 확인하려고 사용함


class MemberManager:
    def __init__(self,file_name="members.txt"):
        self.file_name = file_name   # 사용할 파일 이름 저장
        self.members = []            # 회원 목록 저장용 리스트
        self.session = None          # 로그인 상태 저장용
        self.load_members()          # 프로그램 시작하자마자 파일에 있는 회원을 메모리로 불러온다.

# -------------------------------------------------------------------------------------------------------------
#                                               파일 로드
# -------------------------------------------------------------------------------------------------------------

    def load_members(self):
        self.members = [] # 기존 회원 리스트 초기화(중복 방지)

        if not os.path.exists(self.file_name): # 파일이 없으면?
            self.save_members()                # 빈 파일 생성 후
            return                             # 종료

        with open(self.file_name,"r",encoding="utf-8") as f: # 파일이 있다면 파일 열기
            for line in f:                                   # 파일 한 줄씩 읽기
                data = line.split("|")
                data[4] = True if data[4] == "True" else False
                self.members.append(data)                    # 메모리 리스트에 저장

# -------------------------------------------------------------------------------------------------------------
#                                               파일 저장
# -------------------------------------------------------------------------------------------------------------

    def save_members(self):                                  # 현재 회원 목록을 파일에 저장
        with open(self.file_name,"w",encoding="utf-8") as f: # 파일 열기
            for member in self.members:                      # 회원 한명씩 꺼냄
                f.write(f"{member[0]}|{member[1]}|{member[2]}|{member[3]}|{member[4]}\n") # 파일에 이렇게 저장

# -------------------------------------------------------------------------------------------------------------
#                                                 회원가입
# -------------------------------------------------------------------------------------------------------------

def memers_add(self):
    print("\n[회원가입]")

    uid = input("아이디: ")
    for member in self.members: # 회원 목록(self.members)에 들어있는 회원을 하나씩 꺼내서 member에 넣어라 -> 아이디 찾을 때
        if member[0] == uid:
            print("이미 존재하는 아이디입니다")
            return

    pw = input("비밀번호: ")
    name = input("이름: ")

    self.members.append([uid,pw,name]) # 회원의 정보를 회원 목록(self.members)에 추가하기
    print("회원가입 완료")


# -------------------------------------------------------------------------------------------------------------
#                                                 로그인
# -------------------------------------------------------------------------------------------------------------

def login(self):
    print(":\n[로그인]")
    uid = input("아이디: ")
    pw = input("비밀번호: ")

    if  self.members in self.members:
        if self.members.uid == uid:
            if self.members.pw == pw:
                print(f"{self.members.uid}님 로그인 성공")
                return

            else:
                print("비밀번호가 일치하지 않습니다.")
                return

        else:
            print("아이디가 존재하지 않습니다.")
            return
    else:
        print("회원 정보가 없습니다.")

    # -------------------------------------------------------------------------------------------------------------
    #                                                회원정보 수정
    # -------------------------------------------------------------------------------------------------------------

def member_modify(self):
    if self.session == None:
        print("로그인이 필요합니다.")
        return

    print("""
1. 아이디 변경
2. 비밀번호 변경
3. 이름 변경
4. 뒤로 가기
""")













