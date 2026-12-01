length = int(input('Enter the length of the side: '))
c = 1
for i in range(length):
    if c == 1 or c == length:
        print('* ' * (length - 1) + '*')
        c += 1
    else:
        print('* ' + '  ' * (length - 2) + '*')
        c += 1
