name = input('名前を入力してください：')
age = int(input('年齢を入力してください：'))

if age >= 18:
    print(f'{name}さんは成人です')
else:
    print(f'{name}さんは未成年です')