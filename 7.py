f = open('input.txt', 'r', encoding='utf-8')
lines = f.readlines()
f.close()
f = open('input.txt', 'w', encoding='utf-8')
for i in lines:
    if int(i) != 100:
        f.write(i)
f.close()