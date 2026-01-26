class Item:
    def __init__(self, name, price, qty):
        self.name = name
        self.price = int(price)
        self.qty = int(qty)

    def to_line(self):
        return f"{self.name},{self.price},{self.qty}\n"

    @classmethod
    def from_line(cls, line):
        n, p, q = line.strip().split(",")
        return cls(n, p, q)
