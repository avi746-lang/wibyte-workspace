import random

done = False

while not done:
    try:
        num1 = int(input('Please give me a number\n'))
        done = True
    
    except:
        print('That is an invalid input.')


done = False

while not done:
    try:
        num2 = int(input('Please give me another number\n'))
        done = True
    
    except:
        print('That is an invalid input.')
# Defines num1 and num2
# Does not allow invalid inputs using try and except


op = random.randint(0, 2)
print()
# Gives a random number from 0 to 2 (int)

op_list = ['+', '-', '*']
# Makes a list to store operators

if op == 0:
    rhs = num1 + num2

elif op == 1:
    rhs = num1 - num2

else:
    rhs = num1 * num2
# Tells what rhs means

print()
print('Can you tell me the missing operator? (+, -, *)\n')  
qn = str(num1) + ' __ ' + str(num2) + ' = ' + str(rhs) + '\n'
ans = input(qn)
# Frames the question and answer

if ans == op_list[op]:
    print('Good job')

else:
    print('Pathetic')
    print('The correct answer is', op_list[op])
# Decides if you're answer is correct, or terrible
# Gives you correct answer if wrong

print()
print('Lets make it harder...by adding another number!')

choose = random.randint(0, 2)
if choose == 0:
    print('The chosen difficulty is Normal')
    num3 = random.randint(0, 100)
    print()
    print('The number I picked is ', num3)

if choose == 1:
    print('The chosen difficulty is Normal')
    num3 = random.randint(0, 100)
    print()
    print('The number I picked is ', num3)

if choose == 2:
    print('The chosen difficulty is HARD')
    num3 = random.randint(100, 1000)
    print()
    print('The number I picked is ', num3)
# Picks a random difficulty
# 1 in 3 chance to be HARD

op1 = random.randint(0, 2)
op2 = random.randint(0, 1)
print()

if op1 == 0:
    rhs = num1 + num2

if op1 == 1:
    rhs = num1 - num2

if op1 == 2:
    rhs = num1 * num2


if op2 == 0:
    rhs = rhs + num3

if op2 == 1:
    rhs = rhs - num3
# Tells what rhs means

print()
print('Can you tell me the missing operators?\n')
qn = str(num1) + ' __ ' + str(num2) + ' __ ' + str(num3) + ' = ' + str(rhs) + '\n'
ans = input(qn)
# Frames the question and answer

if ans[0] == op_list[op1] and ans[1] == op_list[op2]:
    print('Good job!')

else:
    print('Terrible')
    print('The correct answer is', op_list[op1] + op_list[op2])
# Decides if you're answer is correct, or terrible
# Gives you correct answer if wrong

ans2 = input('Do you want to continue? (y/n)\n')
# Asks if you want to continue

if ans2 == 'y':
    print()
    num_in_qn = input('Pick a random number from 4-10\n')

if ans2 == 'n':
    print()
    print('Bye!')

n_numbers = int(num_in_qn)
list_numbers = []
list_ops = []

for kk in range(n_numbers):
    list_numbers.append(random.randint(1, 100))

for kk in range(n_numbers-1):
    list_ops.append(op_list[random.randint(0 ,1)])
print()

rhs = list_numbers[0]
for kk in range(len(list_ops)):
    if list_ops[kk] == '+':
        rhs = rhs + list_numbers[kk+1]
    elif list_ops[kk] == '-':
        rhs = rhs - list_numbers[kk+1]

qn = ''
for kk in range(n_numbers):
    if kk <= n_numbers - 2:
        qn = qn + str(list_numbers[kk]) + ' __ '
    else:
        qn = qn + str(list_numbers[kk]) + ' = ' + str(rhs) + '\n'

answer = input(qn)

for kk in range(n_numbers - 1):
    if answer[kk] == list_ops[kk]:
        if kk == n_numbers - 2:
            print('Good job!')
    else:
        print('Terrible')
        break