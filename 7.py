def pcreate(arr):
    counter = 1
    primenumbers = arr
    while(True):
        
        tf = True
        val = primenumbers[len(primenumbers)-1]+counter
        
        for i in range(len(primenumbers)-1):
            if(val % primenumbers[i] == 0):
                tf = False
                break

        if(tf):
            return val
        
        counter += 1
                

        
test_arr = [2]
for i in range(10001):
    test_arr.append( pcreate(test_arr))
    
print(test_arr[len(test_arr)-1])  
print("Done")
