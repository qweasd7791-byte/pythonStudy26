class Member:
    def __init__ (self, id, uid, pw, name, role="user", active=True):
        self.id = id
        self.uid = uid
        self.pw = pw
        self.name = name
        self.role = role
        self.active = active

    @classmethod
    def from_db(cls, row : dict): # db에서 가져온 딕셔너리를 member 객체로 바꾼다.
        #            row: db에서 가져온 한 줄 데이터
        #            row : dict -> row는 딕셔너리
        if not row:      # 값이 없으면
            return None  # None으로 처리

        return cls(     # db에서 가져온 값들을 하나씩 꺼내서 Member를 새로 만들어라
            id = row.get("id"),
            uid = row.get("uid"),
            pw = row.get("pw"),
            name = row.get("name"),
            role = row.get("role"),
            active = bool(row.get("active"))
            #        bool: 1->True | 0->False로 바꿔준다.
        )

    def is_admin(self):
        return self.role == "admin"

    def is_member(self):
        return self.role == "member"
