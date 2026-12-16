import time
import colorama
from colorama import Fore, Back, Style
import pyfiglet

print()
print('H', end = '\r')
time.sleep(0.15)
print('He', end = '\r')
time.sleep(0.15)
print('Hel', end = '\r')
time.sleep(0.15)
print('Hell', end = '\r')
time.sleep(0.15)
print('Hello')
time.sleep(0.5)
print()

name = input('What is your name? ')
starter = ('Nice name, ')
print(starter + name)
print()

print(Fore.RED + 'Are you ready', end = '\v')
time.sleep(0.15)
print('to be the first', end = '\v')
time.sleep(0.15)
print('one to time-travel?', end = '\v')
print()
print()


answer = input(Fore.YELLOW + 'Yes or No? ')
if answer.lower() == 'no':
   print(Fore.YELLOW + 'It\'s not your choice, ', 'so buckle up!', sep = '\t') 

elif answer.lower() == 'yes':
    print('I\'m happy ', 'you are excited!', ' Let\'s go!', sep = '\t')

else:
    print('Come ', 'on!', sep = '\t')
print()

print('First, tell me you\'re age')
age = input('How old are you? ')

# Time travelling to Jesus\'s birthday, YEAR 0...

time.sleep(2)
print()
print()

print(Fore.CYAN + '55555', '4   4', '33333', '22222', '  1  ', sep = '\t')
print(Fore.GREEN + '5    ', '4   4', '    3', '    2', '  1  ', sep = '\t')
print(Fore.BLUE + '55555', '44444', '33333', '22222', '  1  ', sep = '\t')
print(Fore.WHITE + '    5', '    4', '    3', '2    ', '  1  ', sep = '\t')
print(Fore.CYAN + '55555', '    4', '33333', '22222', '  1  ', sep = '\t')

time.sleep(0.5)
print(Fore.MAGENTA + '')
spaces = 7*' '
print('B', spaces , sep = '' , end = '')
print('L', spaces , sep = '' , end = '\b')
print('A', spaces , sep = '' , end = '\b\b')
print('S', spaces , sep = '' , end = '\b\b\b')
print('T', spaces , sep = '' , end = '\b\b\b')
print(' ', spaces , sep = '' , end = '\b\b\b\b')
print('O', spaces , sep = '' , end = '\b\b\b\b')
print('F', spaces , sep = '' , end = '\b\b\b\b\b')
print('F!!!', spaces , sep = '' , end = '\b\b\b\b\b\b\b')

time.sleep(2)
print(Style.BRIGHT + '')
print(Fore.RED + '')

print('Oh no! The rocket is malfunctioning!')

# This person is COOKED


time.sleep(1.5)
print()
print('--Losing', 'Altitude--', sep = '++\v++')

time.sleep(1.5)
print(Style.RESET_ALL)
print(Fore.GREEN)

panicking = ('Hurry! Fix the spaceship!')
print(panicking)

time.sleep(1.5)
print(Fore.RESET + 'Meanwhile...')

time.sleep(1.5)
print()
print('ZZZ', 'ZZZ', 'ZZZ', sep = '\f')

# The person is sleeping...

time.sleep(1.5)
print(Fore.MAGENTA)
print('I forgot he was a', age,'year old...', end = '\nOh well...')

# Nothing to say here... RIP

print()
print()
time.sleep(1.5)
message = pyfiglet.figlet_format('GAME OVER', font = "banner3-D" )
print(message, end = '\nAt least you tried...')
