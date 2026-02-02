from LMS.common.session import Session
from LMS.domain.Member import Member

class MemberService:

    @classmethod
    def load(cls): # 로그인한 회원, 전체 회원 같은 공통 데이터를 클래스 단위로 관리하려고 사용
        conn = Session.get_connection() # db랑 면결하는 통로 -> pymysql로 만든 db 연결 객체
        try: # 에러가 발생하면 주지 않게 보호
            with conn.cursor() as cursor:
            #                     cursor는 sql을 실행하는 도구
                cursor.execute('SELECT count(*) as cnt from members')
            #                   Member 테이블에서 개수나온 것을 cnt변수에 넣어라
                count = cursor.fetchone()['cnt']
            #                  fetchone -> sql 실행 결과 한 줄 가져오기
            #                             결과 중 'cnt'값만 꺼내서
            #   count 변수에 저장
            print(f"시스템에 현재 등록된 회원수는 {count}명 입니다.")


        except:  # try 안에서 에러 발생 시 출력
            print("")

        finally: # 에러가 나든 안 나든 무조건 실행
            conn.close()
            # db 연결은 반드시 닫아야함
            # 안 그러면 서버터짐