f = open('input.txt', 'r', encoding='utf-8')
g = open('output.txt', 'w', encoding='utf-8')
for i in f:
    g.write(i.upper())
f.close()
g.close()