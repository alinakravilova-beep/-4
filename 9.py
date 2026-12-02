import os
os.makedirs('simple', exist_ok=True)
f = open('input.txt', 'r', encoding='utf-8')
g = open('simple/output.txt', 'w', encoding='utf-8')
i = 1
for t in f:
    if i % 2 == 0:
        g.write(t)
    i += 1
f.close()
g.close()