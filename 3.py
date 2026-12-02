f = open('input.txt', 'r', encoding='utf-8')
g = open('output.txt', 'w', encoding='utf-8')
for i in f:
    if i:
        g.write(i[0])
f.close()
g.close()