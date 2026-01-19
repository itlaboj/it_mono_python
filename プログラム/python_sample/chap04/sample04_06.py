#クラスの定義
class Human:
    name = ''
    age = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age 

    def introduce(self):
        print(f'名前：{self.name}')
        print(f'年齢：{self.age}')

#インスタンスの生成
h = Human('山田太郎', 23)

#メソッドの呼び出し
h.introduce()
