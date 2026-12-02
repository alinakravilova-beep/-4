f = open('input.txt', 'r', encoding='utf-8')
g = open('output.txt', 'w', encoding='utf-8')
months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
d, m = map(int, f.readline().split('.'))
n = int(f.readline())
cur = sum(months[:m - 1]) + d
for i in range(n):
    c, date = f.readline().split()
    d, m = map(int, date.split('.'))
    l = sum(months[:m - 1]) + d
    if cur - l > 3:
        g.write(c + '\n')
f.close()
g.close()