from random import randint

print('Nhap Bao, Bua, Keo')
user = input()
computer = randint(0, 2)

if computer == 0:
    computer = 'Bao'
if computer == 1:
    computer = 'Bua'
if computer == 2:
    computer = 'Keo'

print('Choose computer: ' + computer)

if user == computer:
    
    print('Hoa')
elif user == 'Bao':
    if computer == 'Bua':
        print('Win')
    else:
        print('Thua')
elif user == 'Bua':
    if computer == 'Bao':
        print('Lose')
    else:
        print('Win')
elif user == 'Keo':
    if computer == 'Bua':
        print('Thua')
    else:
        print('Win')
else:
    print('Nhap sai')