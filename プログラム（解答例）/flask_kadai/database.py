import mysql.connector

class Diary:
    def __init__(self, no, date, content):
        self.no = no
        self.date = date
        self.content = content

class Dababase:
    def connect_db(self):
        return mysql.connector.connect(
                host = '127.0.0.1',      #localhostでもOK
                user = 'root',
                password = 'root',
                database = 'kadai_db',
        )

    def find_all(self):
        diaries = []

        try:
            with self.connect_db() as con: #データベースへの接続
                with con.cursor(dictionary=True) as cursor: #カーソルを取得
                    sql = 'SELECT no, date, content FROM diaries'

                    cursor.execute(sql)              #selectを投げる
                    records = cursor.fetchall()      #selectの結果を全件タプルに格納

                    for record in records:
                        diary = Diary(record['no'], record['date'], record['content'])
                        diaries.append(diary)
        except:
            diaries = []

        return diaries
    
    def find(self, no):
        diary = None

        try:
            with self.connect_db() as con: #データベースへの接続
                with con.cursor(dictionary=True) as cursor: #カーソルを取得
                    sql = 'SELECT no, date, content FROM diaries WHERE no = %s'

                    cursor.execute(sql, (no, ))              #SQL実行
                    record = cursor.fetchone()      #selectの結果を取得

                    if record:
                        diary = Diary(record['no'], record['date'], record['content'])
        except:
            diary = None

        return diary
    
    def regist(self, date, content):
        result = True

        try:
            with self.connect_db() as con: #データベースへの接続
                with con.cursor(dictionary=True) as cursor: #カーソルを取得
                    sql = 'INSERT INTO diaries(date, content) VALUES(%s, %s)'

                    cursor.execute(sql, (date, content, )) #SQL実行
                    con.commit()
        except:
            con.rollback()
            result = False

        return result
    
    def edit(self, no, date, content):
        result = True

        try:
            with self.connect_db() as con: #データベースへの接続
                with con.cursor(dictionary=True) as cursor: #カーソルを取得
                    sql = 'UPDATE diaries SET date = %s, content = %s WHERE no = %s'

                    cursor.execute(sql, (date, content, no, )) #SQL実行
                    con.commit()
        except:
            con.rollback()
            result = False

        return result
    
    def delete(self, no):
        result = True

        try:
            with self.connect_db() as con: #データベースへの接続
                with con.cursor(dictionary=True) as cursor: #カーソルを取得
                    sql = 'DELETE FROM diaries WHERE no = %s'

                    cursor.execute(sql, (no, )) #SQL実行
                    con.commit()
        except:
            con.rollback()
            result = False

        return result
