import pymysql # pymysql 파일을 불러와서 쓰겠다.

class Session:
    login_member = None

    @staticmethod  # 그냥 클래스 안에 넣어둔 메서드 -> 클래스나 객체 정보는 필요없음
    # db 연결 시 사용하는 함수(로그인 정보 필요 x, 회원 정보 필요 x)
    def get_connection():
        return pymysql.connect(   # db에 접속하는 코드
            host='localhost',     # 내 컴퓨터 = localhost
            user='mcc',           #db 로그인 계정
            password='1234',      # db 로그인 계정
            db='lms',             # 사용할 데이터 이름
            charset='utf8mb4',    # 한글, 이모지까지 제대로 저장하게 설정
            cursorclass=pymysql.cursors.DictCursor
            # 쿼리 결과를 딕셔너리 형태로 처리한다 {'id': 1, 'uid':'hong', 'name':'홍길동'}
            # 이걸 안 쓰면 (1, 'hong', '홍길동')으로 출력됨
        )

    @classmethod   # 클래스의 상태를 다룰 때 사용
    def login(cls, member): # cls -> 클래스 전체: 프로그램 전체에서 공유되는 로그인 정보
        cls.login_member = member  # 현재 로그인한 회원을 이 클래스 전체에서 공유하겠다.

    @classmethod
    def logout(cls):
        cls.login_member = None

    @classmethod
    def is_login(cls): # 로그인 상태인지 확인
        return cls.login_member is not None

    @classmethod
    def is_admin(cls): # 로그인한 회원 권한이 관리자인지 확인
        return cls.is_login() and cls.login_member.role == 'admin'
        #        로그인 상태이고         로그인한 회원 권한이 관리자이면 True / 아니면 False