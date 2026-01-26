class Item:
    def __init__(self, name, price, quantity):
        self.name = name         # 상품 이름
        self.price = price       # 상품 가격
        self.quantity = quantity # 상품 수량

    def to_line(self):
        return f"{self.name}|{self.price}|{self.quantity}"

    @classmethod
    def from_line(cls, line):
        name, price, quantity = line.strip().split("|")
        return cls(name, price, quantity)