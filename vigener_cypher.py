alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ" 
alphabet_lower = "abcdefghijklmnopqrstuvwxyz"
text = input("Input text(only uppercase): ")
key = input("Input key(only uppercase): ")

for _ in range(27, 1, -1):
    long_key = ''
    output = ''
    new_key = ''
    idx_key = 0
    len_key = len(key)

    for i in text:
        if i.isupper() and i in alphabet:
            new_idx_key = idx_key % len_key
            long_key += key[new_idx_key]
            idx_key += 1
        else:
            long_key += i

    idx = 0
    for i in text:
        if i.isupper():
            if ord(i) - ord('A') >= 0:
                current_let = ord(i) - ord('A')
                current_key = ord(long_key[idx]) - ord('A')
                if current_let < current_key:
                    current_let += 26
                output += chr(abs(current_let - current_key) % 26 + ord('A'))
        else:
            output += i
        idx += 1
    
    for i in key:
        temp = ord(i) - 1
        while temp < ord('A'):
            temp += 26
        new_key += chr(temp)

    print(f'Decrypted text with key {key} is: {output}')
    
    key = new_key
