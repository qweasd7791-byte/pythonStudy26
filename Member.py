# 회원관리용 코드를 만든다.
# c -> 회원 추가
# r -> 관리자일 경우(전체 회원보기), 일반 회원(로그인)
# u -> 관리자일 겅우(회원 차단,암호 변경 문의), 일반 회원(내 정보 수정,암호 변경)
# d -> 회원 탈퇴


# 메뉴 구현
run = True # 프로그램 동작 중을 관리하는 변수

menu = """
============================
mbc 아카데미 회원 관리 프로그램
============================
1. 회원가입
2. 로그인
3. 회원보기
4. 내정보수정
5. 프로그램 종료
"""

# 사용할 리스트 변수를 생성한다.
sns = [1.2]                    # 사용자 관리번호
ids =[]                        # 로그인용 id
passwords = ["1234","4321"]    # 로그인용 pw
names = ["관리자", "임효정"]     # 사용자명
emails = []                   # 이메일 주소
admins = [True,False]         # 관리자 유무 관리자 : true, 일반사용자 : false

while run:
    print(menu)
    select = input("1~5 숫자를 입력하세요 : ")


    #==============================================================================================

    if select == "1":
        print("회원가입 메뉴에 진입하였습니다.")

        sn = input("사번: ")
        id = input("아이디: ")

        if id in ids:
            print("이미 존재하는 아이디입니다.")
            continue

        pw = input("비밀번호: ")
        name = input("이름: ")
        email = input("이메일: ")

        print("\n가입한 정보확인") # \n 줄바꿈
        print(f"이름: {name}")
        print(f"아이디: {id}")
        print(f"이메일:{email}")


        if print("가입하시겠습니까?(y/n): ") == "y":

            sns.append(sn)
            ids.append(id)
            passwords.append(pw)
            names.append(name)
            admins.append(False)
            print("회원가입이 완료되었습니다.")
        else:
            print("회원가입 취소")


#========================================================================================
    elif select == "2":
        print("로그인 메뉴에 진입하였습니다")

        id = input("아이디: ")
        pw = input("비밀번호:" )

        if id in ids:
            idx = ids.index(id)
            if pw in passwords[idx]:
                login_user = idx
                print(f"{names[idx]}님 로그인 성공")

                if admins[idx]:
                    print("관리자 계정입니다.")

                else:
                    print("일반 회원 계정입니다.")

            else:
                print("비밀번호가 틀렸습니다.")
        else:
            print("아이디가 없습니다.")


# ========================================================================================

    elif select == "3":
        print("회원 정보 메뉴에 진입하였습니다")

        if login_user is None:  # none = 비회원
            print("로그인 후 이용 가능합니다.")
            continue

        # 관리자
        if admins[login_user]:
            print("\n[전체 회원 목록]")
            for i in range(len(ids)):
                print(f"{i + 1}. {names[i]}|{ids[i]}|{email[i]}|관리자:{admins[i]}")


        # 일반 회원
        else:
            print("\n[내 정보]")
            print(f"이름: {names[login_user]}")
            print(f"아이디: {ids[login_user]}")
            print(f"이메일: {emails[login_user]}")


# ========================================================================================

    elif select == "4":
        print("내 정보 수정 페이지 입니다")
        if login_user is None:
            print("로그인 후 이용 가능합니다.")
            continue

        print("\n내 정보 수정")
        print("1. 이름 변경")
        print("2. 비밀번호 변경")
        print("3. 이메일 변경")

        choice = input("선택: ")

        if choice == "1":
            names[login_user] = input("새 이름: ")
            print("이름 변경 완료")

        elif choice == "2":
            passwords[login_user] = input("새 비밀번호: ")
            print("비밀번호 변경 완료")

        elif choice == "3":
            email[login_user] = input("새 이메일")
            print("이메일 변경 완료")

        else:
            print("잘못된 선택입니다.")



# ========================================================================================

    elif select == "5":
        print("회원가입 프로그램이 종료됩니다")
        run = False


    else:
        print("1~5 사이 값을 입력하세요 : ")

