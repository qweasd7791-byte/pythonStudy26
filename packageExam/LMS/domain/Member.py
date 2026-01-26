class Member:
    def __init__(self, uid, pw, name):
        self.uid = uid
        self.pw = pw
        self.name = name

    def to_line(self):
        return f"{self.uid},{self.pw},{self.name}\n"

    @classmethod
    def from_line(cls, line):
        uid, pw, name = line.strip().split(",")
        return cls(uid, pw, name)
