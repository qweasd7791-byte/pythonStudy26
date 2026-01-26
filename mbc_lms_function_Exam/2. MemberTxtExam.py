# 회원관리용 더미데이터를 파일(메모장)로 저장하여 관리해보자.

import os

# 회원관리 curd를 사용자 지정 함수로 만들어 보자.
# c : 회원가입
# r : 회원리스트 관리자인경우 회원암호 변경, 블랙리스트로생성, 권한 부여
# r : 로그인 id와 pw를 활용하여 로그인 상태 유지 session
# u : 회원정보 수정
# d : 회원탈퇴, 회원비활성화

# 프로그램에서 사용될 변수들
# 전역변수(global) -> py 파일 안에서 전체적으로 사용되는 변수
# 지역변수(local) -> while, if, for, def안에서 사용되는 변수
run = True # while 에서 전체적으로 사용되는 변수(프로그램 구동)
session = None # 로그인상태 저장용 -> 로그인한 사용자의 리스트 인덱스 기억용
FILE_NAME = "members.txt" # 회원 정보를 저장할 메모장 파일명
members = []  # 지금은 비어있지만 좀 있다 메모장에 있는 내용을 가져와 리스트 처리함
# members 구조 :
# [아이디 , 비밀번호, 이름, 권한, 활성화여부]
#  "kkw"   "1234" "김기원" "admin" "True"
#  kkw|1234|김기원|admin|True 로 메모장에 저장될 예정임

# 파일 처리용 함수들!!
def save_members() : # 메모리상에 리스트를 파일로 저장함!!!
    """
    members 리스트 내용을 members.txt 파일에 저장
    """
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        #        상수   덮어쓰기         한글처리용    파일객체
        #                 a = 추가용
        # 메모리에 있는 리스트를 |로 연결하여 한줄로 저장
        for member in members :
            line = f"{member[0]}|{member[1]}|{member[2]}|{member[3]}|{member[4]}\n"
            #                kkw|       1234|      김기원|      admin|       True
            f.write(line)
# save_members() 함수 종료

def load_members() : # 텍스트파일을 전체 불러와 리스트로 만듬!!! 왜?!?!?!?? 중간수정이 안됨
    """
    members.txt 파일을 읽어서 members 리스트에 저장
    """

    # 파일이 없으면 새파일 생성 (암기)
    if not os.path.exists(FILE_NAME): # 지금 디렉토리에 FILE_NAME이 없으면!!!
        #  os.path 는 현재 위치 -> os는 내부 라이브러리지만 기본적으로 포함되지 않아 import 해야 함
        save_members()   # 빈 파일이 members.txt로 생성됨
        return

    # 있으면 파일을 열어서 한 줄씩 읽기
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        #    members.txt  읽기전용       한글지원     f라는 변수에 넣어
        for line in f: # f 파일내용을 한줄씩 line 변수에 넣음
            print(f"변조전 데이터 : {line}")
            # kkw|1234|김기원|admin|True

            # 줄끝에 엔터 제거, |로 분류된거 리스트 화
            data = line.strip().split("|")
            #         맨뒤에 엔터제거
            #                   |를 기준으로 나눔


            # 변조 후 데이터를 확인해보면 모두 다 문자열로 취급함
            data[4] = True if data[4] == "True" else False
            # 받은 변수  넣을 값    data 4번째가 문자열 True이면
            #                                아니면 False를 넣음
            # if data[4] == "True":
            #    data[4] = True
            # else:
            #    data[4] = False
            print(f"변조 후 데이터 : {data}")
            print("--------------------------------")

            # 마지막 members 리스트에 넣는다.
            members.append(data)
            # members.append() 함수 종료


# -------------------------------------------------------------------------------------------------------------
#                                                 회원가입
# -------------------------------------------------------------------------------------------------------------

# 프로그램에서 사용될 함수들
def member_add():
    # 회원가입용 함수
    print("회원가입 페이지입니다.")
    # 회원가입에 필요한 기능을 넣음
    uid = input("아이디 : ")

    # 아이디 중복검사
    for idx, member in enumerate(members) : #
        if member[0] == uid: # {member[0]}|{member[1]}|{member[2]}|{member[3]}|{member[4]}
            #                      uid        pw          name        role        active
            print("이미 존재하는 아이디 입니다.")
            return # 돌아감

    pw = input("비밀번호 : ")
    name = input("이름 : ")

    # 권한 선택
    print("1. 관리자 2.매니저 3.사용자 ")
    roleSelect = input("권한 선택 : ")

    role = "user" # 잘못 클릭해도 user권한으로 기본값
    if roleSelect == "1":
        role = "admin"
    elif roleSelect == "2":
        role = "manager"

    # ====== 입력 종료 =======
    print(f"아이디 : {uid}  이름 : {name} ")
    print(f"권한 : {role}    암호 : {pw} ")
    # ====== 입력값 확인

    save_True = input("저장하려면 y를 누르세요 :")
    if save_True == "y" :
        # 저장 시작!!!
        members.append([uid, pw, name, role, True]) # 리스트로 만듬
        save_members() # 리스트를 파일에 저장
        print("회원가입완료")

# member_add() 함수 종료

print("회원가입 페이지를 종료합니다.")
# 회원가입용 함수 종료


# -------------------------------------------------------------------------------------------------------------
#                                                 로그인
# -------------------------------------------------------------------------------------------------------------

def member_login() :
    # 가입된 회원을 확인하여 로그인 처리 후 session 변수에 인덱스를 넣음
    global session

    print("로그인 페이지입니다.")
    # 로그인에 필요한 기능을 넣음

    uid = input("아이디: ")
    pw = input("비밀번호: ")

    for idx, member in enumerate(members) : # 리스트를 돌면서 번호랑 값을 동시에 꺼낸다.
        # enumerate() = 번호(인덱스) + 값을 같이 준다.(회원 데이터 + 그 회원의 번호(인덱스)를 동시에 얻기 위해 사용함
        if member[0] == uid: # 아이디가 같으면
            if member[1] == pw: # 비밀번호도 같은지 본다.
                if member[4] == False:
                    print("비활성화된 계정입니다.")
                    return

                session = idx # 지금 로그인한 사람이 members 리스트에 몇번째인지 기억하는 것
                print(f"{member[0]}님 로그인 성공 ({member[3]})") # 아이디, 비밀번호 모두 일치하면 로그인 성공
                return

            else:
                print("비밀번호가 일하지 않습니다")
                return

    else:
        print("존재하지 않는 아이디입니다.")


    print("로그인 페이지를 종료합니다.")
    # 회원로그인용 함수 종료

# -------------------------------------------------------------------------------------------------------------
#                                                 관리자
# -------------------------------------------------------------------------------------------------------------

def member_admin() :
    # 관리자가 로그인 했을 경우 할수 있는 기능을 작성
    print("관리자 전용 페이지입니다.")
    # 다른 사용자 암호 변경 코드

    # 블랙리스트로 변환 -> active를 False

    # 권한 부여 -> 사용자의 권한roles를 변경 (manage <-> user)

    print("관리자 전용 페이지를 종료합니다.")
    # 관리자가 사용자 변경사항 함수 종료

# -------------------------------------------------------------------------------------------------------------
#                                                 로그아웃
# -------------------------------------------------------------------------------------------------------------

def member_logout() :
    # 회원 로그아웃으로 상태 변경 -> session 값을 None으로 변경
    # 로그인 상태인지를 확인하고 session을 None으로 변경
    global session

    if session is None:
        print("로그인 상태가 아닙니다.\n로그인을 먼저 진행해 주세요.")
        return

    print(f"{members[session][0]}님 로그아웃 완료")
    session = None

    print("로그아웃 페이지를 종료합니다.")
    # 로그아웃 함수를 종료

# -------------------------------------------------------------------------------------------------------------
#                                                회원정보 수정
# -------------------------------------------------------------------------------------------------------------

def member_modify():
    # 회원 정보 수정
    print("회원 정보 수정 페이지입니다.")
    # 로그인 상태인지를 확인하고 자신의 정보를 확인하고 수정한다.

    if session is None:
        print("로그인 상태가 아닙니다.")
        return

    print("""
[회원정보 수정]
1. 이름 변경
2. 비밀번호 변경
3. 뒤로 가기
""")

    choice = input("번호 선택: ")

    if choice == "1":
        members[session][2] = input("변경 할 이름: ")
        print("이름 변경 완료")

    elif choice == "2":
        members[session][1] = input("변경 할 비밀번호: ")
        print("비밀번호 변경 완료")

    elif choice == "3":
        return

    else:
        print("잘못된 선택입니다.")

    save_members()

    print("회원 정보 수정 페이지를 종료합니다.")
    # 회원정보 수정 종료

# -------------------------------------------------------------------------------------------------------------
#                                                회원 탈퇴
# -------------------------------------------------------------------------------------------------------------

def member_delete():
    # 회원 탈퇴 또는 회원 유휴등 처리
    global session

    print("회원 탈퇴 페이지입니다.")
    # 로그인 상태인지를 확인하고 탈퇴는 pop, 유휴(active=False)

    if session is None: # 로그인 상태인지 아닌지 확인
        print("로그인 상태가 아닙니다.\n로그인을 먼저 진행해 주세요.")
        return

    confirm = input("정말 탈퇴하시겠습니까?(y/n): ")
    if confirm == "y":


        members[session][4] = False # 회원 활성화 여부를 False 처리하여 비할성화 상태로 만든다.

        save_members()

        print("회원 탈퇴 완료")
        session = None

    print("회원 탈퇴 페이지를 종료합니다.")
    # 회원탈퇴 종료

# -------------------------------------- 기능에 대한 함수 생성 끝-------------------------------------------

def main_menu() :
    print(f"""
    ==== 엠비씨아카데미 회원관리 프로그램입니다======
    1. 회원가입    2. 로그인     3. 로그아웃
    4. 회원정보수정      5. 회원탈퇴
    9. 프로그램 종료
    """)
# 메인메뉴용 함수 종료

def member_add_menu() : # 회원가입에서 사용할 메뉴
    print(f"""
    ----- 회원권한을 확인하세요.---------
    1. 관리자    2. 팀장    3. 일반사용자 
    """)

# ------------------------------------------ 메뉴 함수 끝 -----------------------------------------------

# 프로그램 시작!!!!

load_members()  # 프로그램 시작시 파일을 불러오기!!!
print(members)
while run : # 메인 프로그램 실행 코드
    main_menu() # 위에서 만든 메인 메뉴함수를 실행
    select = input(">>>") # 키보드로 메뉴 선택
    if select == "1" : # 회원가입 코드
        member_add()   # 회원가입용 함수 호출

    elif select == "2" : # 로그인 메뉴 선택
        member_login() # 로그인용 함수 호출

    elif select == "3" : # 로그아웃 메뉴 선택
        member_logout() # 로그아웃 함수 호출

    elif select == "4" : # 회원정보 수정 선택
        member_modify()  # 회원정보 수정 함수 호출

    elif select == "5" : # 회원탈퇴 선택
        member_delete()     # 회원정보 삭제 함수 호출

    elif select == "9" : # 프로그램 종료 선택
         run = False

    else:
        print("잘못 입력하셨습니다.")
# while문 종료