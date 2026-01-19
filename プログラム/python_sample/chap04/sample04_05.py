#クラスの定義
class TV:
    ch = 1

    def change(self, ch):
        self.ch = ch

    def display(self):
        print(f'現在のチャンネル：{self.ch}')

#インスタンスの生成
t = TV()

#チャンネルの変更と表示
t.change(4)
t.display()
