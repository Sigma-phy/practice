k = 100 # kまでの素数を求める
print('2')
for n in range(3, k+1, 2):  # nは3以上k以下の奇数
    for m in range(3, int(n**0.5) + 1, 2):
       if n%m == 0:
           break     #内側のforループを抜ける
    else:
        print(n)