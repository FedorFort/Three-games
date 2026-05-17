import random as ran

def play_in_random():
    number_random = ran.randint(0, 9)
    tries = int(input('How many tries do you want?: '))
    print(' ')
    try_numbers = 0

    for i in range(tries):
        number_player = int(input('Enter a number from 0 to 9: '))

        print(' ')

        if number_random == number_player:
            print('Well done, you guessed it!')
            break

        elif number_random != number_player:
            try_numbers += 1
            
            if try_numbers == tries:
                print('You guessed wrong!', ' ', 'The attempts are over!', sep = '\n')
                break
            else:
                print('You guessed wrong, try again!', ' ', sep = '\n')

def casino():
    first_slot = ran.randint(1, 3)
    second_slot = ran.randint(1, 3)
    third_slot = ran.randint(1, 3)

    print('|', first_slot, '|', second_slot, '|', third_slot, '|')

    print(' ')

    if first_slot == second_slot == third_slot:
        print('Jackpot!')
    else:
        print('You\'re out of luck!')

    print(' ')

    choice = input('Do you want to play again?: ')

    print(' ')

    if choice == 'yes':
        casino()
    else:
        print('Okay, the game is over.')

def kmb():
    machine_chose = ran.randint(1, 3)
    print('Choose one of three: ', 
          '1. Stone', 
          '2. Scissors', 
          '3. Paper', 
          ' ', sep = '\n' 
          )
    your_chose = int(input('Enter the selected number: '))

    print(' ')
    
    if machine_chose == your_chose:
        print('Draw!')

    if machine_chose == 1 and your_chose == 2:
        print('You lost!')
    elif machine_chose == 2 and your_chose == 3:
        print('You lost!')
    elif machine_chose == 3 and your_chose == 1:
        print('You lost!')

    if machine_chose == 2 and your_chose == 1:
        print('You won!')
    elif machine_chose == 3 and your_chose == 2:
        print('You won!')
    elif machine_chose == 1 and your_chose == 3:
        print('You won!')

    print(' ')

    choice = input('Do you want to play again?: ')

    print(' ')

    if choice == 'yes':
        kmb()
    else:
        print('Okay, the game is over.')

def base():
    print(' ', 
        'List of available games: ', 
        '1. Guess the number', 
        '2. Casino', 
        '3. Rock, paper, scissors', 
        ' ', sep = '\n'
        )

    play_number = int(input('Enter game number: '))

    print(' ')

    if play_number == 1:
        print(play_in_random())
    elif play_number == 2:
        print(casino())
    elif play_number == 3:
        print(kmb())

    print(' ')

    restart_prog = input('Do you want to restart the program?: ')

    print(' ')

    if restart_prog == 'yes':
        base()
    else:
        print('Okay, all the best!')
    
print(base())