# 대부분 프로그래밍에서 1번이 되는(start) 파일을 main으로 만든다.

# 목표 : mbc 아카데미 Lms 프로그램을 만들어보자.
# 회원 관리 : 시스템 담당자, 교수, 행정 직원, 학생, 손님, 학부모
# 성적 관리 : 교수가 성적 등록,수정
#            행정 담당자가 학기마다 백업(성적 이전하고 삭제)
#            학생은 개인 성적 열람, 성적 출력
#            손님은 학교 소개 페이지 열람
#            학부모는 자녀 학사 관리
# 게시판 : 회원제, 비회원제, 문의 사항, Q&A

# 필요한 변수들
run = True # 메인 메뉴용 while문
# subRun = True # 보조 메뉴용 while문
session = None # 로그인한 사용자의 인덱스를 기억하고 있는

# 필요한 리스트
# 회원에 대한 리스트
sns = [1] # 회원에 대한 번호
ids = ["kkw"] # id에 대한 리스트
pws = ["1234"] # 암호 대한 리스트
group = ["admin"] # 회원 등급
# admin(관리자), stu(학생), guest(손님) ....

# 성적에 대한 리스트
pythonScore =[] # 파이썬 점수들
dataBaseScore = [] # 데이터 베이스 점수들
wwwScore = []   # 프론트 점수들
totalScore = [] # 총점들
avgScore = []   # 평균들
groupScore = [] # 등급들
stuIdx = []     # 학생의 인덱스(학번) <-> 회원의 sns

# 게시판에 대한 리스트
board_no = [] # 게시물의 번호
board_title = [] # 게시물의 제목
board_content = [] # 게시물의 내용
board_writer = [] # 게시물 작성자 <-> 회원의 sns


# 메뉴 구성
mainMenu = """
==================================
MBC 아카데미 LMS에 오신 걸 환영합니다.

1. 로그인(회원가입)
2. 성적 관리
3. 게시판
4. 관리자 메뉴
9. 프로그램 종료

"""

memberMenu = """
---------------------
회원가입 메뉴입니다.

1. 로그인
2. 회원 가입
3. 회원 정보 수정
3. 회원 탈퇴

9. 회원관리 메뉴 종료

"""

scoreMenu = """
-----------------------------
성적관리 메뉴입니다.

1. 성적 입력 (교수 전용)
2. 성적 보기 (개인용)
3. 성적 수정 (교수 전용)
4. 성적 백업 (행정 직원 전용)

9. 성적 관리 메뉴 종료

"""


boardMenu = """
--------------------------
회원제 게시판 입니다.

1. 
2.
3.
4.
5.

9.

"""


# 주 실행문 구현
while run:
    print(mainMeun) # 메인메뉴 출력용(메인 메뉴가 출력됨)
    select = input(">>>") # 사용자가 주메뉴선택 값을 select에 넣는다.

    if select == 1:
        print("로그인(회원가입) 메뉴로 진입합니다.")


    subRun = True
    while subRun: # 부메뉴용 반복용
        print(memberMenu) # 회원관리 메뉴가 출력

        subselect = input(">>>") # 회원 부메뉴 선택 값을 select에 넣는다.

#----------------------------------------------------------------------------------------------------

        if subselect == "1":
            print("로그인 메뉴")

            login_id = input("아이디: ")
            login_pw = input("비밀번호: ")

            if login_id in ids:
                idx = ids.index(login_id)
                if pws[idx] == login_pw:
                    session = idx
                    print(f"{login_id}님 로그인 성공")
                else:
                    print("비밀번호가 틀렸습니다.")

            else:
                print("존재하지 않는 아이디 입니다.")

#-----------------------------------------------------------------------------------------------------

        elif subselect == "2":
            print("회원가입 메뉴")

            new_id = input("아이디: ")
            if new_id in ids:
                print("이미 존재하는 아이디 입니다.")
                continue

            new_pw = input("비밀번호: ")

            print("\n가입 정보 확인")
            print(f"아이디: {new_id}")
            print(f"비밀번호: {new_pw}")

            if input("가입하시겠습니까? (y/n):") == "y":
                ids.append(new_id) # 괄호가 넣을 값
                pws.append(new_pw)
                group.append("stu")
                print("회원가입 완료.")

            else:
                print("회원가입 취소.")


#-----------------------------------------------------------------------------------------------------

        elif subselect == "3":
            print("회원 정보 수정")

            if session is None:
                print("로그인 후 이용 가능합니다.")
                continue

            print("\n내 정보 수정")
            print("1. 아이디 수정")
            print("2. 비밀번호 수정")

            choice = input("번호 선택:" )
            if choice == "1":
                ids[session] = input("새로운 아이디: ")
                print("아이디 변경 완료.")

           if choice == "2":
                pws[session] = input("새로운 비밀번호: ")
                print("비밀번호 변경 완료.")

            else:
                print("잘못된 접근입니다.")

    #------------------------------------------------------------------------------------------------

        if subselect == "4":
            print("회원 탈퇴 메뉴로 진입합니다.")

            if session is None:
                print("로그인 후 이용 가능합니다.")
                continue

            if input("탈퇴하시겠습니까? (y/n):") == "y":
                ids.pop(session)
                pws.pop(session)
                group.pop(session)

                print("탈퇴가 완료되었습니다.")

            else:
                print("탈퇴가 완료되지 않았습니다.")

#---------------------------------------------------------------------------------------------------

        elif subselect == "9":
            print("회원가입 메뉴를 종료합니다.")
            subRun = False # 회원 while 종료

        else:   # 1,2,3,4,9 말고 다른 키를 넣은 경우
            print("잘못된 메뉴를 선택하셨습니다.")

#====================================================================================================

if select == "2":
    print("성적 관리 메뉴로 진입합니다.")

    subRun = True
    while subRun:  # 부메뉴용 반복용
        print(scoreMenu)  # 성적관리 메뉴가 출력

        subselect = input(">>>")

#--------------------------------------------------------------------------------------------------

        if subselect == "1":
            print("성적 입력 메뉴로 진입합니다.")

        if subselect == "2":
            print("성적 보기 메뉴로 진입합니다.")

        if subselect == "3":
            print("성적 수정 메뉴로 진입합니다.")

        if subselect == "4":
            print("성적 백업 메뉴로 진입합니다.")

        if subselect == "9":
            print("성적 관리 메뉴를 종료합니다.")



