alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ" 
alphabet_lower = "abcdefghijklmnopqrstuvwxyz"

s = input("Input text: ")

for n in range(51):

    rot = n - 25
    cesar_out = ""
    
    for i in s:
        if 0 <= ord(i) - ord('A') <= 25:
            j = ((ord(i) - ord('A')) + rot) % 26
            cesar_out += alphabet[j]
        elif 26 <= ord(i) - ord('A') <= 52:
            j = ((ord(i) - ord('A')) + rot + 20) % 26
            cesar_out += alphabet_lower[j]
        else:
            cesar_out += i
    print(f'Decrypted text with key {rot} is: {cesar_out}')








# CAPTURE THE FLAG
# DISTRIBUTED DENIAL OF SERVICE
# THE MATRIX HAS YOU
# SQL INJECTION
# MAN-IN-THE-MIDDLE ATTACK