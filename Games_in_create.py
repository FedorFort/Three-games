import random as ran

def play_in_random():
    number_random = ran.randint(0, 9)
    tries = int(input('Сколько ты хочешь попыток?: '))
    print(' ')
    try_numbers = 0

    for i in range(tries):
        number_player = int(input('Введите число от 0 до 9: '))

        print(' ')

        if number_random == number_player:
            print('Молодец, ты угадал!')
            break

        elif number_random != number_player:
            try_numbers += 1
            
            if try_numbers == tries:
                print('Ты не угадал!', ' ', 'Попытки закончились!', sep = '\n')
                break
            else:
                print('Ты не угадал, попробуй ещё раз!', ' ', sep = '\n')

def casino():
    first_slot = ran.randint(1, 3)
    second_slot = ran.randint(1, 3)
    third_slot = ran.randint(1, 3)

    print('|', first_slot, '|', second_slot, '|', third_slot, '|')

    print(' ')

    if first_slot == second_slot == third_slot:
        print('Джекпот!')
    else:
        print('Тебе не повезло!')

def kmb():
    machine_chose = ran.randint(1, 3)
    print('Выберите одно из трёх: ', 
          '1. Камень', 
          '2. Ножницы', 
          '3. Бумага', 
          ' ', sep = '\n' 
          )
    your_chose = int(input('Введите выбранный номер: '))

    print(' ')
    
    if machine_chose == your_chose:
        print('Ничья!')

    if machine_chose == 1 and your_chose == 2:
        print('Ты проиграл!')
    elif machine_chose == 2 and your_chose == 3:
        print('Ты проиграл!')
    elif machine_chose == 3 and your_chose == 1:
        print('Ты проиграл!')

    if machine_chose == 2 and your_chose == 1:
        print('Ты выиграл!')
    elif machine_chose == 3 and your_chose == 2:
        print('Ты выиграл!')
    elif machine_chose == 1 and your_chose == 3:
        print('Ты выиграл!')
    

print(' ', 
    'Список доступных игр: ', 
      '1. Угадай число', 
      '2. Казино', 
      '3. Камень, ножницы, бумага', 
      ' ', sep = '\n'
      )

play_number = int(input('Введите номер игры: '))

print(' ')

if play_number == 1:
    print(play_in_random())
elif play_number == 2:
    print(casino())
elif play_number == 3:
    print(kmb())