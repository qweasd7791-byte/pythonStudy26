run = True
login_user = None # 현재 로그인한 사용자 인덱스

menu = """
===========================
mbc 아카데미 회원 관리 프로그램
===========================
1. 회원가입
2. 로그인
3. 회원 보기
4. 내 정보 수정
5. 프로그램 종료
"""


# 회원 데이터
ids = [1.2]
passwords = ["1234","4321"]
names = ["관리자","김수빈"]
emails = ["admin@mbc.com","qwe@mbc.com"]
admins = [True,False]


while run:
    print(menu)
    select = input("번호를 입력하세요.")
    if select == "1":
        print("회원가입")

        user_id = input("아이디를 입력하세요: ")
        user_pw = input("비밀번호를 입력하세요: ")
        user_name = input("이름을 입력하세요: ")
        user_email = input("이메일을 입력하세요: ")

        ids.append(user_id)
        passwords.append(user_pw)
        names.append(user_name)
        emails.append(user_email)
        admins.append(False)

        print("회원가입이 완료되었습니다")

    elif select == "2":
        print("로그인")
        login_id = input("아이디: ")
        login_pw = input("비밀번호: ")

         # 아이디 존재 확인
        if login_id not in ids:
            print("존재하지 않는 아이디입니다")

        else:
             index = ids.index(login_id)      # 회원 아이디들 안에 로그인 하려는 아이디가 있는지 확인

                # 비밀번호 비교
        if passwords[index] == login_pw:
                print("로그인이 완료되었습니다")

        else:
                print("비밀번호를 다시 입력해주세요")

    # ====================================================================

    elif select == "3":
        print("회원 보기")

    # 관리자
    if admins[login_user]:
        print("\n[전체회원목록]")
        for i in range(len(ids)):
            print("아이디: ",ids[i],
                  \ 이름




    elif select == "4":
        print("내 정보 수정")
    elif select == "5":
        print("프로그램 종료")
        run = False
    else:
        print("잘못된 입력입니다")
