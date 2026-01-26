
class Member:
    def __init__(self, name, uid, pw, role, active = True):
        self.name = name      # 이름
        self.uid = uid        # 아이디
        self.pw = pw          # 비밀번호
        self.role = role      # 권한
        self.active = active  # 활성화 여부


    def to_line(self):
        return f"{self.name}|{self.uid}|{self.pw}\n"

    @classmethod
    def from_line(cls, line):
        uid, name, pw = line.strip().split("|")
        return cls(name, uid, pw, role=True)

    def is_admin(self):
        return self.role == "admin"