f = open('input.txt', 'r', encoding='utf-8')
g = open('output.txt', 'w', encoding='utf-8')
d = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
for m in d:
    s = 0
    for i in range(m):
        s += int(f.readline())
    g.write(str(s / m) + '\n')
f.close()
g.close()