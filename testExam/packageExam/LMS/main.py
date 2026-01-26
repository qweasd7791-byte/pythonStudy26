from testExam.packageExam.LMS.service import MemberService

member_service = MemberService()



def main():
    run = True
    while run:
        print("""
===========================
환영합니다. LMS 페이지입니다.
===========================
1. 회원가입
2. 로그인
3. 로그아웃
4. 회원 보기
5. 회원 정보수정
6. 탈퇴하기
9. 프로그램 종료
""")



        sel = input("번호 선택: ")
        if sel == "1":
            member_service.signup()
        elif sel == "2":
            member_service.login()
        elif sel == "3":
            member_service.logout()
        elif sel == "4":
            member_service.list()
        elif sel == "5":
            member_service.modify()
        elif sel == "6":
            member_service.delete()
        elif sel == "9":
            print("프로그램을 종료합니다.")
            run = False
        else:
            print("잘못 입력입니다.")

if __name__ == "__main__":
    main()