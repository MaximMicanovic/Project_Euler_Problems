num_1 = ["One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
num_2 = ["Ten", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]
num_3 = ["Hundred", "Thousand"]
el_teen = ["Ten","Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"]


def letter_word_creator(i):
    i_string = str(i)[::-1]
    first_number = 0
    
    temp_letter = ""
    for x, ii in enumerate(i_string):
        temp_int = int(ii)
        if(x == 0): 
            if(temp_int != 0):
                first_number = temp_int
                temp_letter = num_1[temp_int-1]
                
                
        elif(x == 1):
            if(temp_int != 0):
                if(temp_int == 1):
                    temp_letter = el_teen[temp_int+ first_number - 1]
                else:
                    temp_letter = num_2[temp_int-1] + temp_letter
            
        elif(x == 2):
            if(temp_int != 0):
                if(temp_letter == ""):
                    temp_letter = num_1[temp_int-1] + num_3[0]
                else:
                    temp_letter = num_1[temp_int-1] + num_3[0] + "and" + temp_letter

        elif(x == 3):
            if(temp_int != 0):
                temp_letter = num_1[temp_int-1] + num_3[1] + temp_letter
        else:
            print("Something is Wrong")

    return temp_letter


letter_tot = 0

for i in range(1, 1001):
    word = letter_word_creator(i)
    print(word)
    letter_tot += len(word)
    


print(letter_tot)

