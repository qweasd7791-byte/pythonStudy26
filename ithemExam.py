# 상품에 대한 curd를 구현해보자!!!
# C -> 새상품 등록
# R -> 전체상품 목록
# R -> 단일상품 자세히 보기
# U -> 상품 수정
# D -> 상품 품절(매진)

# 사용할 변수 전역변수
run = True

item_names = ["노트북","모니터"] # 상품명
unit_prices = [1200000, 400000] # 단가
quantity = [40, 25]               # 수량
product_info = ["AI용 삼성노트북, LG24인치 LED"] # 상품 정보
category = ["가전", "잡화"]  # 상품분류


# 사용할 함수(메서드)
def new_item():
    # 새상품 추가용 실행문....

    print("\n[새 상품 등록]")

    name = input("상품명: ")
    price = input("가격: ")
    quantity = input("수량: ")
    info = input("상품 정보: ")

    item_add_menu()
    category_number = input("상품 분류 선택: ")

    if category_number == "1":
        category_number = "교재"

    if category_number == "2":
        category_number = "잡화"

    if category_number == "3":
        category_number = "음식"

    if category_number == "4":
        category_number = "패션"

    else:
        print("잘못된 번호 선택")


    item_names.append(name)
    unit_prices.append(price)
    quantity.append(quantity)
    product_info.append(info)
    category.append(category_number)

    print("상품 등록 완료")




def item_list():
    # 리스트 출력용 for item in item_names:
    print("-------------상품 리스트--------------")
    print("번호 | 상품명 | 가격 | 수량 | 상품 분류")
    print("------------------------------------")

    for item in range (len(item_names)):
        print(f"{item} | {item_names[item]} | {unit_prices[item]} | {quantity[item]} | {category[item]}")



def item_view():
    print("상품 자세히 보기")
    # 상품에 대한 상세 정보 표시

    idx = int(input("자세히 볼 상품 번호: ")) # int = 문자열을 정수로 바꿔준다.

    # idx가 0보다 크거나 같고 상품 개수보다 작은가?
    if 0 <= idx < len(item_names):
        print("[상품 상세보기]")
        print("상품명: ", item_names[idx])
        print("가격: ", unit_prices[idx])
        print("수량: ", quantity[idx])
        print("상품 정보: ", product_info[idx])

    else:
        print("상품이 존재하지 않습니다.")



def item_update():
    print("상품 수정 하기")
    # 상품에 대한 내용 수정하기

    idx = int(input("수정할 상품 번호:"))

    # idx가 0 이상이고 상품 개수보다 작은가?
    if 0 <= idx < len(item_names):
        print("수정하지 않으려면 Enter를 누르세요.")

        # 수정 전 기존 값 보여주기
        name = input(f"상품명 {item_names[idx]}: ")
        price = input(f"가격 {unit_prices[idx]}: ")
        quantity = input(f"수량 {quantity[idx]}: ")
        product_info = input(f"상품 정보 {product_info[idx]}: ")










def item_delete():
    print("item_delete() 함수 호출 완료")
    print("상품 삭제 하기")
    # 상품 품절, 삭제하기

def main_menu():
    print("""
=================================
엠비씨 아카데미 쇼핑몰 입니다.

1. 상품등록
2. 상품리스트
3. 상품자세히보기
4. 상품수정하기
5. 상품삭제하기

9. 프로그램 종료   
    """)

def item_add_menu():
    print("""
==== 상품 추가용 메뉴에 진입======
1. 교재
2. 잡화
3. 음식
4. 패션

9. 종료
    """)

# 프로그램 주실행 코드 시작!!!
while run :
    main_menu() # 메인메뉴 함수 호출하여 출력

    select = input("숫자입력 : ")
    if select == "1":
        item_add_menu() # 아이템 추가용 메뉴 함수
        new_item() # 아이템 추가용 코드

    elif select == "2":
        item_list()

    elif select == "3":
        item_view()

    elif select == "4":
        item_update()

    elif select == "5":
        item_delete()

    elif select == "9":
        run = False

    else:
        print("잘못된 숫자를 입력하셨습니다.")
        print("다시 입력하세요!!!!")
        
