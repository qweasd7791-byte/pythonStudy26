from packageExam.LMS.domain.Item import Item

class ItemService:
    def __init__(self):
        self.Items = []
        self.load()


    def load(self):
        self.Items = []
        with open("data/item.txt", "r", encoding="utf-8") as f:
            for line in f:
                self.Items.append(Item.from_line(line))

    def save(self):
        with open("data/item.txt", "w", encoding="utf-8") as f:
            for item in self.Items:
                item.save()


    def add(self):

        def logout(self):
            if self.session is None:
                print("로그인 후 이용 가능합니다. ")
                return


        name = input("상품 이름: ")
        price = input("가격: ")
        quantity = input("수량: ")
        self.Items.append(Item(name, price, quantity))
        self.save()
        print("상품 등록 완료")
