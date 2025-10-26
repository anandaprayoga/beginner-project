import random

start_num = 1
end_num = 10

try_again = True
guess_this = random.randint(start_num, end_num)

while try_again:
    decision = ''
    print('------------------------------------------------------------')
    user_num = input(f'Guess the number between {start_num} to {end_num}: ')

    if int(user_num) == guess_this:
        print('Congratulations you guess the correct number!')
        decision = input('Stop repeat? Type Y to stop or N to continue:  ')
        if decision == 'Y' or decision == 'y':
            try_again = False
        elif decision == 'N' or decision == 'n':
            guess_this = random.randint(start_num, end_num)
            try_again = True
    else:
        print('Oops, you guess the wrong number, try again!')