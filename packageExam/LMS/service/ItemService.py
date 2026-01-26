import os
from packageExam.LMS.domain.Item import Item

class ItemService:
    def __init__(self):
        self.items = []
        self.load()

    def load(self):
        if not os.path.exists("items.txt"):
            open("items.txt", "w").close()
            return

        with open("items.txt", "r", encoding="utf-8") as f:
            for line in f:
                self.items.append(Item.from_line(line))

    def save(self):
        with open("items.txt", "w", encoding="utf-8") as f:
            for i in self.items:
                f.write(i.to_line())

    def add(self):
        n = input("이름: ")
        p = input("가격: ")
        q = input("수량: ")
        self.items.append(Item(n, p, q))
        self.save()
        print("상품 등록 완료")
