gender = input('性別を入力してください：')
age = int(input('年齢を入力してください：'))

if gender == '男':
    if age >= 18:
        print('成人男性です')
    else:
        print('未成年男性です')
else:
    if age >= 18:
        print('成人女性です')
    else:
        print('未成年女性です')