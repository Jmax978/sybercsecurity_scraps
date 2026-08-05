from hashlib import sha256                                  

chars = 'abcdefghijklmnopqrstuvwxyz'                       
comb = "" 
user_input = str(input("Желаемая концовка хэша: "))
# перебираем комбинации двухсимвольных сочетаний для подбора хэша
# последние два шестнадцатеричных значения которого будут равны ASCII коду нужного нам символа
for ch1 in chars:                                           
  for ch2 in chars:                   
    for ch3 in chars:
      for ch4 in chars:
        comb = ch1 + ch2 + ch3 + ch4                    
        comb_byte = comb.encode()                               
        hash = sha256(comb_byte).hexdigest()                    
        if hash[(len(user_input) * -1)::] == user_input:                         
          print("Текст, для которого подобрали хэш: ", comb)
          print("Хэш:", hash)  
print("end")