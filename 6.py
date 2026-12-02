f = open('input.txt', 'r', encoding='utf-8')
g = open('output.txt', 'w', encoding='utf-8')
try:
    n = int(f.readline())
    count = 0
    for i in f:
        count += 1
    if count == n:
        g.write('YES')
    else:
        g.write('NO')
except ValueError:
    g.write('ERROR')
f.close()
g.close()