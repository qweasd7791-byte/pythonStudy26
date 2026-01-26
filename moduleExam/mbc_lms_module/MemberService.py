# 회원에 관한 CRUD를 구현
# 부메뉴와 함께 run() 메서드를 진행


class MemberService:
    def __init__(self):
        # 클래스 생성 시 필요한 변수들.....
        members = [] # 모든 회원이 들어있는 2차원 리스트

    def run(self):
        # 부메뉴 구현 메서드
        subrun = True
        while subrun:
            print("""
            ---------------------------------------
            1. 로그인
            2. 회원가입
            3. 회원 정보 수정
            4. 회원 탈퇴
            5. 로그아웃
                  
            9. 회원 서비스 종료
            """)
            subselect = input(">>>")
            if subselect == "1":
                print("로그인 메서드 호출")
                uid = input("아이디: ")
                pw = input("비밀번호: ")



            elif subselect == "2":
                print("회원가입 메서드 호출")


            elif subselect == "3":
                print("회원 정보 수정 메서드 호출")

            elif subselect == "4":
                print("회원 탈퇴 메서드 호출")

            elif subselect == "5":
                print("로그아웃 메서드 호출")

            elif subselect == "9":
                print("회원 서비스 종료")
                subrun = False

            else:
                print("잘못된 번호입니다.")
                print("다시 입력해주세요.")