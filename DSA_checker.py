user_input = str(input("begin? Y/N "))

while user_input != "N":
    hash = int(input())
    p, q, g = map(int,input().split())
    y = int(input())
    r, s = map(int,input().split())

    w, temp = 0, 1
    while w == 0:
        if ((temp * s) % q) == 1:
            w = temp
            pass
        temp += 1
        
    u1 = (hash * w) % q
    u2 = (r * w) % q
    v = (((g ** u1) * (y ** u2)) % p) % q

    if v == r: print("OK") 
    else: print("FAIL")
    
    user_input = str(input("continue? Y/N "))
print("farewell!")