# 회원관리 crud를 함수로 만들어보자
# c -> 회원가입
# r -> 회원리스트(관리자인 경우 회언 암호 변경, 블랙리스트로 생성, 권한 부여)
# r -> 로그인(ID와 PW를 활용하여 로그인 상태 유지 session)
# u -> 회원정보수정
# d -> 회원 탈퇴, 회원 비활성화

# 프로그램에서 사용될 변수
# 전역변수(global) -> py 파일 안에서 전체적으로 사용되는 변수
# 지역변수(local) -> while, if, for, def 안에서 사용되는 변수
run = True # while에서 전체적으로 사용되는 변수(프로그램 구동)
session = None # 로그인 상태 저장용 -> 로그인한 사용자의 리스트 인덱스 기억용
# session은 지금 로그인한 사람의 번호(인덱스)임


#프로그램에서 사용될 리스트들 (더미 데이터)
# sns = [1,2,3] # 회원번호들  # 회원삭제 및 추가시 번호가 흔들릴 수 있음(인덱스만)
ids = ["kkw", "lhj","ljj"] # 로그인 아이디들
pws = ["1234","5678","8888"] # 암호들
names =["김기원","임효정","이재정"] # 사용자명들
phones = ["010-1111-1111","010-2222-2222"] # 전화번호들
roles = ["admin","manager","user"] # 사용자 권한(admin, manager, user)
active = [True,True,True] # 회원사용중, 탈퇴, 중지, 블랙리스트 등...
# active = True는 정상회원이라는 뜻


# -------------------------------------------------------------------------------------------------------------
#                                                 회원가입
# -------------------------------------------------------------------------------------------------------------

def member_add():
    print("\n[ 회원가입 ]")

    name = input("이름: ")
    new_id = input("아이디: ")

    if new_id in ids:
        print("이미 존재하는 아이디입니다.")
        return

    pw = input("비밀번호: ")
    phone = input("전화번호: ")

    print("""
권한 선택
1. 관리자
2. 매니저
3. 일반 사용자
""")
    role_set = input("번호 선택: ")

    if role_set == "1":
        role = "admin"
    elif role_set == "2":
        role = "manager"
    else:
        role = "user"

    ids.append(new_id)
    pws.append(pw)
    names.append(name)
    phones.append(phone)
    roles.append(role)
    active.append(True) # 새로 가입한 회원을 "사용 가능한 상태로 추가" -> 정상 회원(이 사람은 정상 회원 입니다.)

    print("회원가입 완료!")


# -----------------------------------------------------------------------------------------------------------
#                                                  로그인
# -----------------------------------------------------------------------------------------------------------

def member_login():
    global session # 이 함수에서 전역 변수 session을 쓰겠다는 선언 -> 함수 안에서 전역 변수 값을 바꾸고 싶으면 global

    print("\n[ 로그인 ]")
    login_id = input("아이디: ")

    if login_id not in ids:
        print("아이디가 존재하지 않습니다.")
        return

    idx = ids.index(login_id)  # 입력한 아이디가 몇번째 회원인지 찾기
    login_pw = input("비밀번호: ")

    if login_pw != pws[idx]: # !=은 같지 않다.(다르다)
        print("비밀번호가 틀렸습니다.")
        return # 함수 즉시 종료(틀리면 아래 코드 전부 실행 안됨)

    if not active[idx]:
        print("비활성화된 계정입니다.")
        return

    session = idx # 지금 로그인한 사람은 idx번 회원이다.
    print(f"{names[session]}님 로그인 성공 ({roles[session]})")


# 전화번호로 아이디 찾기
def find_id():
     print("\n아이디 찾기")
     input_phone = input("가입한 전화번호: ")
     if input_phone in phones:
         idx = phones.index(input_phone)
         print(f"회원님의 아이디는 [{ids[idx]}]입니다.")

     else:
         print("일치하는 회원 정보가 없습니다.")


# 아이디로 비밀번호 바꾸기
def change_id():
    print("\n비밀번호 찾기")
    input_id = input("아이디: ")
    input_phone = input("전화번호: ")

    if input_id in ids:
        idx = ids.index(input_id)

        if input_phone == phones[idx]:
            new_pw = input("새 비밀번호: ")
            new_pw_check = input("비밀번호 확인: ")
            if new_pw != new_pw_check[idx]:
                print("비밀번호가 일치하지 않습니다.")
                return

            pws[idx] = new_pw
            print("비밀번호가 변경되었습니다.")

    else:
        print("존재하지 않는 아이디입니다.")


# --------------------------------------------------------------------------------------------------------
#                                                로그아웃
# --------------------------------------------------------------------------------------------------------
def member_logout():
    global session

    if session is None:
        print("이미 로그아웃 상태입니다.")
        return

    session = None # 로그인한 사람이 없다.
    print("로그아웃 완료")


# -----------------------------------------------------------------------------------------------------------
#                                                회원정보 수정
# -----------------------------------------------------------------------------------------------------------

def member_modify():
    global session

    if session is None:
        print("로그인 후 이용 가능합니다.")
        return

    print("""
[ 회원 정보 수정 ]
1. 이름 변경
2. 아이디 변경
3. 비밀번호 변경
0. 뒤로가기
""")

    choice = input("번호 선택: ")

    if choice == "1":
        names[session] = input("새 이름: ") # 지금 로그인한 회원의 이름을 새로 입력한 값으로 바꾼다.
        print("이름 변경 완료")

    elif choice == "2":
        new_id = input("새 아이디: ")
        if new_id in ids:
            print("이미 사용 중인 아이디입니다.")
            return
        ids[session] = new_id
        print("아이디 변경 완료")

    elif choice == "3":
        old_pw = input("현재 비밀번호: ")
        if old_pw != pws[session]:
            print("비밀번호가 일치하지 않습니다.")
            return
        pws[session] = input("새 비밀번호: ")
        print("비밀번호 변경 완료")

    elif choice == "0":
        return

    else:
        print("잘못된 선택입니다.")


# -------------------------------------------------------------------------------------------------------------
#                                                  회원 탈퇴
# -------------------------------------------------------------------------------------------------------------

def member_delete():
    global session

    if session is None:
        print("로그인 후 이용 가능합니다.")
        return

    confirm = input("정말 탈퇴하시겠습니까? (y/n): ")
    if confirm != "y":
        print("탈퇴 취소")
        return

    active[session] = False # 지금 로그인한 회원의 계정을 비활성화한다.
    print("회원 탈퇴 완료")
    session = None


# ------------------------------------------------------------------------------------------------------------
#                                                메인 메뉴
# ------------------------------------------------------------------------------------------------------------

def main_menu():
    print("""
===========================
회원 관리 프로그램

1. 회원가입
2. 로그인
3. 로그아웃
4. 회원 정보 수정
5. 회원 탈퇴
9. 프로그램 종료
===========================
""")


# ------------------------------------------------------------------------------------=----------------------
#                                               프로그램 실행
# -----------------------------------------------------------------------------------------------------------

while run:
    main_menu()
    select = input("메뉴 선택: ")

    if select == "1":
        member_add()
    elif select == "2":
        member_login()
    elif select == "3":
        member_logout()
    elif select == "4":
        member_modify()
    elif select == "5":
        member_delete()
    elif select == "9":
        print("프로그램 종료")
        run = False
    else:
        print("잘못된 입력입니다.")

