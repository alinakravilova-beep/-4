try:
    f = open('input.txt', 'r', encoding='utf-8')
    g = open('output.txt', 'w', encoding='utf-8')
    a, b, c = map(int, f.read().split())
    g.write(str(a / b + c))
    f.close()
    g.close()
except ValueError:
    g.write('data error')
except ZeroDivisionError:
    g.write('division by 0')