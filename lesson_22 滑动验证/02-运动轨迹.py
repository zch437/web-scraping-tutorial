'''
匀速的运动
加速运行
'''

x0 = 0
v = 10
target = 100

while True:
    x0 += v
    x0 = min(x0, target)
    print(x0)
    if x0 >= target:
        break

x0 = 0
v = 10
target = 100
while True:
    x0 += v
    v += 2
    x0 = min(x0, target)
    print(x0)
    if x0 >= target:
        break