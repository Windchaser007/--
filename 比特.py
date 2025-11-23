bits = [1,1,1,0]
res = []
i = 0
while i < len(bits):
    if bits[i] == 0:
        res.append('a')
        i += 1
    else:
        res.append('b')
        i += 2
if res[-1] == 'a':
    print('True')
else:
    print('False')

