from service.MemberService import MemberService
from service.ScoreService import ScoreService
from service.BoardService import BoardService
from service.ItemService import ItemService

ms = MemberService()
ss = ScoreService()
bs = BoardService()
isv = ItemService()

while True:
    print("""
1. 회원가입
2. 로그인
3. 성적등록
4. 게시글 작성
5. 상품등록
9. 종료
""")

    sel = input("선택: ")

    if sel == "1": ms.signup()
    elif sel == "2": ms.login()
    elif sel == "3": ss.add_score()
    elif sel == "4": bs.write()
    elif sel == "5": isv.add_item()
    elif sel == "9": break
