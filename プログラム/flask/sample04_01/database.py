import mysql.connector

class Product:
    def __init__(self, id, name, price):
        self.id = id
        self.name = name
        self.price = price

class Dababase:
    def connect_db(self):
        return mysql.connector.connect(
                host = '127.0.0.1',      #localhostでもOK
                user = 'root',
                password = 'root',
                database = 'sample_db',
        )

    def find_all(self):
        products = []

        try:
            with self.connect_db() as con: #データベースへの接続
                with con.cursor(dictionary=True) as cursor: #カーソルを取得
                    sql = 'SELECT id, name, price FROM products'

                    cursor.execute(sql)              #selectを投げる
                    records = cursor.fetchall()      #selectの結果を全件タプルに格納

                    for record in records:
                        product = Product(record['id'], record['name'], record['price'])
                        products.append(product)
        except:
            products = []

        return products
    
    def find(self, id):
        product = None

        try:
            with self.connect_db() as con: #データベースへの接続
                with con.cursor(dictionary=True) as cursor: #カーソルを取得
                    sql = 'SELECT id, name, price FROM products WHERE id = %s'

                    cursor.execute(sql, (id, ))              #SQL実行
                    record = cursor.fetchone()      #selectの結果を取得

                    if record:
                        product = Product(record['id'], record['name'], record['price'])
        except:
            product = None

        return product
    
    def regist(self, id, name, price):
        result = True

        try:
            with self.connect_db() as con: #データベースへの接続
                with con.cursor(dictionary=True) as cursor: #カーソルを取得
                    sql = 'INSERT INTO products VALUES(%s, %s, %s)'

                    cursor.execute(sql, (id, name, price, )) #SQL実行
                    con.commit()
        except:
            con.rollback()
            result = False

        return result
    
    def edit(self, id, name, price):
        result = True

        try:
            with self.connect_db() as con: #データベースへの接続
                with con.cursor(dictionary=True) as cursor: #カーソルを取得
                    sql = 'UPDATE products SET name = %s, price = %s WHERE id = %s'

                    cursor.execute(sql, (name, price, id, )) #SQL実行
                    con.commit()
        except:
            con.rollback()
            result = False

        return result
    
    def delete(self, id):
        result = True

        try:
            with self.connect_db() as con: #データベースへの接続
                with con.cursor(dictionary=True) as cursor: #カーソルを取得
                    sql = 'DELETE FROM products WHERE id = %s'

                    cursor.execute(sql, (id, )) #SQL実行
                    con.commit()
        except:
            con.rollback()
            result = False

        return result
