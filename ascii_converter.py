cypher = int(input('Что нужно сделать? Шифр Цезаря / Шифр Виженера / Перевод (1/2/3): '))

def out_err(text):
    print("\033[37m{}".format(''))
    print("\033[31m{}".format(text))
    print("\033[37m{}".format(''))

match cypher:
    case 1:
        s = input('Исходный текст: ')
        rot = int(input('Сдвиг: '))
        result_cesar = ''
        for i in range(len(s)):
            print(chr(int(ord(s[i])) + rot), end = '')
        
    case 2:
        print('Введи текст, затем последовательно ключи, STOP для отмены')
        text = input('Закодированный текст:')
        key = input('Ключ:')
        if key.isupper():
            while key != "STOP":
                long_key = ''
                output = ''
                idx_key = 0
                len_key = len(key)
                for i in text:
                    if i.isupper():
                        new_idx_key = idx_key % len_key
                        long_key += key[new_idx_key]
                        idx_key += 1
                    else:
                        long_key += " "
                print(f'Ключ, наложенный на текст: {long_key}')
                print('Закодированный текст(ASCII): ', end='')
                idx = 0
                for i in text:
                    if i.isupper():
                        if ord(i) - ord('A') >= 0:
                            current_let = ord(i) - ord('A')
                            current_key = ord(long_key[idx]) - ord('A')
                            if current_let < current_key:
                                current_let += 26
                            output += chr(abs(current_let + current_key) % 26 + ord('A'))
                            print(abs(current_let + current_key) % 26 + ord('A'), end=' ')
                    else:
                        output += i
                    idx += 1   
                print(f'\n\nРаскодированно с ключом {key} : {output}\n')
                key = input('Новый ключ, STOP - отмена: ')
        else:
            out_err("//ERROR_KEY_IS_NOT_UPPER")

    case 3:
        type01 = int(input('Тип исходного значения ASCII/Текст (1/2): '))
        if type01 == 2:
            s = input('Исходный текст: ')
            print("Переведённое значение в ASCII: ", end = '')
            for i in range(len(s)):
                print(ord(s[i]), end = ' ')
        elif type01 == 1:
            s = list(map(int, input('Исходное значение: ').split()))
            print("Переведёный текст: ", end = '')
            for i in range(len(s)):
                print(chr(s[i]), end = '')
        else:
            out_err("//ERROR_WRONG_INPUT_FOUND")
        
    case _:
        out_err("//ERROR_WRONG_INPUT_FOUND")