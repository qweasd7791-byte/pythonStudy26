# 회원 관리 : 시스템 담당자, 판매자, 구매자
# 게시판 : 회원제, 문의 사항, Q&A

# 필요한 변수들
run = True # 메인 메뉴용 while문
# subRun = True # 보조 메뉴용 while문
session = None # 로그인한 사용자의 인덱스를 기억하고 있는


# 필요한 리스트
# 회원에 대한 리스트
ids = []
pws = []
nick = []
phone = []


# 상품에 대한 리스트
post_no = [] # #중복되지 않는 유일한 값
post_title = [] # 게시글의 제목
post_content = [] # 게시글의 내용
post_price = [] # 게시글의 가격
post_writer = [] # 작성자
post_like = []   # 좋아요
post_view = [] # 조회수


# 게시판에 대한 리스트



mainMenu = """
==================================
페이지에 오신 걸 환영합니다.

1. 로그인(회원가입)
2. 상품 관리
3. 게시판
4. 관리자 메뉴
5. 프로그램 종료

"""


memberMenu = """
---------------------
회원가입 메뉴입니다.

1. 회원가입
2. 로그인
3. 회원 정보 수정
4. 로그아웃
5. 회원 탈퇴
6. 회원관리 메뉴 종료

"""


productMenu = """
---------------------
상품 관리 메뉴입니다.
 
1. 판매 게시글 등록
2. 판매 게시글 전체 목록
3. 판매 게시글 자세히 보기
4. 판매 게시글 수정
5. 판매 게시글 삭제
6. 상품 관리 메뉴 종료

"""


boardMenu = """
--------------------------
회원제 게시판 입니다.

1. 문의 사항
2. 리뷰 쓰기
3. 게시판 메뉴 종료

"""

while run:
    print(mainMenu)
    select = input(">>>")

#===============================================================================

    if select == "1":
        print("로그인(회원가입)")



        subRun = True
        while subRun:  # 부메뉴용 반복용
            print(memberMenu)  # 회원관리 메뉴가 출력

            subselect = input(">>>")  # 회원 부메뉴 선택 값을 select에 넣는다.

#------------------------------------------------------------------------------------

            if subselect == "1":
                print("회원가입")

                new_id = input("아이디: ")

                if new_id in ids:
                    print("이미 존재하는 아이디입니다.")
                    continue

                new_pw = input("비밀번호: ")

                print("\n가입 정보 확인")
                print(f"아이디: {new_id}")
                print(f"비밀번호: {new_pw}")

                if input("가입하시겠습니까? (y/n)") == "y":
                    ids.append(new_id)
                    pws.append(new_pw)
                    nick.append("")
                    phone.append("")
                    print("회원가입 완료")


                else:
                    print("회원가입 취소")

#-------------------------------------------------------------------------------

            elif subselect == "2":
                print("로그인")

                login_id = input("아이디: ")
                login_pw = input("비밀번호: ")


                if login_id in ids:
                    idx = ids.index(login_id)
                    if pws[idx] == login_pw:
                        session = idx         # 로그인한 회원 인덱스 저장
                        print(f"{login_id}님 로그인 성공")

                    else:
                        print("비밀번호가 일치하지 않습니다.")

                else:
                    print("존재하지 않는 아이디입니다.")

#------------------------------------------------------------------------------

            elif subselect == "3":
                print("회원 정보 수정")

                if session is None:
                    print("로그인 후 이용 가능합니다.")
                    continue

                print("\n회원 정보 수정")
                print("1. 닉네임 수정")
                print("2. 전화번호 변경")
                print("3. 비밀번호 변경")

                choice = input("번호 선택:")
                if choice == "1":
                    nick[session] = input("새 닉네임: ")
                    print("닉네임 수정 완료")

                elif choice == "2":
                    phone[session] = input("새 전화번호: ")
                    print("전화번호 변경 완료")


                elif choice == "3":
                    pws[session] = input("새 비밀번호: ")
                    print("비밀번호 변경 완료")

                else:
                    print("잘못된 접근입니다.")

#-----------------------------------------------------------------------------

            elif subselect == "4":
                session = None
                print("로그아웃 완료")


            elif subselect == "5":
                print("회원 탈퇴")

                if session is None:
                    print("로그인 후 이용 가능합니다.")
                    continue

                if input("탈퇴하시겠어요? (y/n)") == "y":
                    print("\n탈퇴하는 이유를 알려주세요.")
                    print("1. 앱 사용이 불편해요.")
                    print("2. 사고 싶은 물품이 없어요.")
                    print("3. 새 계정을 만들고 싶어요.")
                    print("4. 직접 입력")

                    choice = input("번호 선택:")
                    if choice == "1":
                        print("어떤 점이 불편했는지 알려주시면 개선해볼게요.")
                        input()

                    elif choice == "2":
                        print("키워드를 등록하고 알림을 기다려 보세요.")

                    elif choice == "3":
                        print("다시 가입하지 않아도 휴대폰 번호를 바꿀 수 있어요.")

                    elif choice == "4":
                        input()

                    ids.pop(session)
                    pws.pop(session)
                    nick.pop(session)
                    phone.pop(session)
                    print("탈퇴 완료")

#------------------------------------------------------------------------------

            elif subselect == "6":
                print("회원관리 메뉴 종료")
                subRun = False

            else:
                print("잘못된 접근입니다.")


#==============================================================================

    elif select == "2":
        print("상품 관리")

        subRun = True
        while subRun:  # 부메뉴용 반복용
            print(productMenu)  # 상품관리 메뉴가 출력

            subselect = input(">>>")  # 상품 부메뉴 선택 값을 select에 넣는다.

#--------------------------------------------------------------------------------

            if subselect == "1":
                print("판매 게시글 등록")

                title = input("제목: ")
                content = input("내용: ")
                price = input("가격: ")
                writer = input("작성자: ")

                post_title.append(title)
                post_content.append(content)
                post_price.append(price)
                post_writer.append(writer)

                no = len(post_no) + 1

                post_no.append(no)
                post_like.append(0)  # 좋아요 -> 좋아요는 0부터 시작
                post_view.append(0)  # 조회수 -> 조회수는 0부터 시작
                # 초기값 설정

                print(f"{no}번의 게시글이 등록되었습니다.")

#----------------------------------------------------------------------------------

            elif subselect == "2":
                print("판매 게시글 전체 목록")

                print("-------------------------------------------")
                print("번호\t 제목\t 가격\t 작성자\t 조회수\t 좋아요\t")
                print("-------------------------------------------")



                if len(post_no) == 0:
                    print("등록된 게시글이 없습니다.")
                    continue

                for i in range(len(post_no)):  # 게시글의 개수만큼 반복 (0 ~ 게시물 수까지 인덱스 처리용)
                    print(f"{post_no[i]}\t {post_title[i]}\t {post_content[i]}\t {post_price[i]}\t {post_writer[i]}\t {post_like[i]}\t {post_view[i]}")

#---------------------------------------------------------------------------------

            elif subselect == "3":
                print("판매 게시글 자세히 보기")

            elif subselect == "4":
                print("판매 게시글 수정")

            elif subselect == "5":
                print("판매 게시글 삭제")

            elif subselect == "6":
                print("상품 관리 메뉴 종료")

#==================================================================================

    elif select == "3":
        print("게시판")

#=================================================================================

    elif select == "4":
        print("관리자 메뉴")

#===================================================================================

    elif select == "5":
        print("프로그램 종료")
