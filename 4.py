f = open('input.txt', 'r', encoding='utf-8')
g = open('output.txt', 'w', encoding='utf-8')
for i in f:
    if len(i.strip()) > 20:
        g.write(i)
f.close()
g.close()