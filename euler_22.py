import time
#print(f.read(1))
#type() function tells me what sort of variable it is
#ord() function tells me the ASCII value

#for i in range(26):
#    print(chr(65+i))

# "A" = 65
def read_names():
    #projecteuler.net_resources_documents_0022_names.txt
    f = open("projecteuler.net_resources_documents_0022_names.txt", "r")
    name_list = []

    while True:
        char = f.read(1)
        word = ""
        if(char == ""):
            break
        if(char != '"' and char != ',' and char != ' '):
            while True:
                word = word+char
                char = f.read(1)
                if(char == '"'):
                    break
            name_list.append(word)
    return name_list

#if n1 comes before n2 this is basically for the bubble sort
def valuate_names(n1, n2, pointer=0):
    if(pointer > len(n1)-1):
        return False
    if(pointer > len(n2)-1):
        return True

    if(ord(n1[pointer]) > ord(n2[pointer])):
        return True
    elif(ord(n1[pointer]) < ord(n2[pointer])):
        return False
    else:
        return valuate_names(n1, n2, pointer+1)


def bubble_sort_names(l):
    changed = True
    names = l
    temp = None

    #lets try the merge sort
    while(changed == True):
        changed = False
        for i in range(len(names)-1):
            if(valuate_names(names[i], names[i+1])):
                temp = names[i]
                names[i] = names[i+1]
                names[i+1] = temp
                changed = True

    return names

def merge_sort_names(l):
    mem = []
    mem.append([l])
    mem.append([])

    while True:

        for item in mem[0]:
            mem[1].append(item[0:len(item)//2])
            mem[1].append(item[len(item)//2: len(item)])

        mem[0] = mem[1]
        mem[1] = []

        if(len(mem[0][0]) == 1):
            break

    mem = mem[0]

    #Arrays of the size two will be sorted
    for i in range(len(mem)):
        if(len(mem[i]) == 2):
            if(valuate_names(mem[i][0], mem[i][1])):
                temp = mem[i][0]
                mem[i][0] = mem[i][1]
                mem[i][1] = temp

    #Now the data has been divided into parts
    #Now for the reassembly into order

    while True:
        mem_replace = []
        for item in range(0, len(mem), 2):
            new_mem = []
            p1 = 0
            p2 = 0
            while(p1 < len(mem[item]) and p2 < len(mem[item+1])):
                #this is for when i know the algorithm works
                #if(valuate_names(mem[item][p1], mem[item][p2])):
                statement = valuate_names(mem[item][p1], mem[item+1][p2])
                if(statement == True):
                    new_mem.append(mem[item+1][p2])
                    p2 += 1
                elif(statement == False):
                    new_mem.append(mem[item][p1])
                    p1 += 1
                #Only needed for numbers
                #elif(mem[item][p1] == mem[item+1][p2]):
                #    new_mem.append(mem[item][p1])
                #    p1 += 1

            if(p1 < len(mem[item])):
                for i in range(p1, len(mem[item])):
                    new_mem.append(mem[item][i])

            elif(p2 < len(mem[item+1])):
                for i in range(p2, len(mem[item+1])):
                    new_mem.append(mem[item+1][i])
            mem_replace.append(new_mem)

        mem = mem_replace
        if(len(mem) == 1):
            #This need to be here so that the lenght can be one else the algorithm dosent work
            mem = mem[0]
            return mem



_names = read_names()

#871065624
_names = merge_sort_names(_names)

#871198282
#_names = sorted(_names)

score = 0
for i, name in enumerate(_names):
    name_score = 0
    for letter in name:
        name_score += ord(letter)-64
    score += (name_score*(i+1))
    print(name_score, i+1, (name_score*(i+1)), score)

print(score)
