import sys

def converting(s):
    values = []
    number_text = ""
    if_space = False

    for i in range(len(s)):
        if(s[i] == " "):
            values.append(int(number_text))
            number_text = ""
        elif(s[i] == '\n'):
            values.append(int(number_text))
            number_text = ""
            break
        else:
            number_text = number_text+s[i]

    return values

def create_data(s):
    rows = []
    file = open(s)
    for line in file:
        rows.append(converting(line))
    file.close()
    return rows

def paths(rows):
    paths = []
    for i,row in enumerate(rows):
        biggest = 0

        #Finding the biggest in the row
        for j, value in enumerate(row):
            if(value > row[biggest]):
                biggest = j

    return paths

def counting(st, pos = 0):
    if(st[pos] == 0):
        st[pos] = 1
        return st
    elif(pos+1 == len(st)):
        st[pos] = 0
        return st
    else:
        st[pos] = 0
        return counting(st, pos+1)

def loading(p):
    sys.stdout.write("\033[A \033[A")
    print("[", end="")
    for i in range(100):
        if(i <= int(p*100)):
            print("|", end="")
        else:
            print(" ", end="")
    print("]")



def bruteforce(rows, steps):
    the_sum = 0
    valuation = 0

    #For the paths it's explored
    pointer = 0

    #For the location
    location = 0

    for i,row in enumerate(rows):
        biggest = 0

        move_list = [0]*steps
        down = 0

        #Loading bar
        loading((i/len(rows)))

        #I'll make a list count as in binary
        for j in range((2**steps)):
            pointer = location
            valuation = 0

            #print(move_list)
            for h,move in enumerate(move_list):
                pointer += move

                if(i+(h+1) > len(rows)-1):
                    break
                valuation += rows[i+(h+1)][pointer]
                #print(valuation, " row:",(i+h+1))

            if(valuation > biggest):
                biggest = valuation
                down = move_list[0]

            move_list = counting(move_list)

        #print(row[location], " Location, row")
        the_sum += row[location]
        location += down

    return the_sum

#Storing the strings
_rows = create_data("projecteuler.net_resources_documents_0067_triangle.txt")
#_paths = paths(_rows)
print(bruteforce(_rows, 19))

#I can see how many of them i can connect and what the sum of their connections are
#The valuation can be that i try first to just find the largest number in the next rows

#Then I can try to connect the next possible largest number and see what that sum is and then i can compare the sums


#Should the program maybe brute force the next five numbers and select from the most apropriate path??
#I'll try to brute force the 5 next rows
