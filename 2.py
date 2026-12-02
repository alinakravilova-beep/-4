f = open('input.txt', 'r', encoding='utf-8')
g = open('output.txt', 'w', encoding='utf-8')
for i in f:
    if i.startswith('A') or i.startswith('a'):
        g.write(i)
f.close()
g.close()