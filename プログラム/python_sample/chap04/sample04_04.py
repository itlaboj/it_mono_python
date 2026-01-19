#クラスの定義
class Human:
    name = ''
    age = 0

    def introduce(self):
        print(f'名前：{self.name}')
        print(f'年齢：{self.age}')

#インスタンスの生成
h = Human()

#メンバ変数へ値の代入
h.name = '山田太郎'
h.age = 23

#メソッドの呼び出し
h.introduce()
