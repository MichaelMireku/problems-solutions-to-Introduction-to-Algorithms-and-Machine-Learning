
#check_if_symmetric(string)
#Return
#True if the input string is symmetric(i.e.apalindrome),
#and
#False if not. You can ignore capitalization

def check_if_symmetric(string):
    string=string.lower() #ignore capitalization
    pal = True
    i, j = 0, len(string)-1
    while i < j:
        if string[i] != string[j]:
            pal = False
            break
    
        i += 1
        j -= 1


    half = len(string) // 2
    sym = True
    for i in range(half):
        if len(string) // 2 == 0: #even number
            if string[i] != string[i+half]:
                sym = False
                break            
        else:
            if string[i] != string[i+half+ 1]:
                sym = False
                break
                
    print("symmetrical" if sym else "not symmetrical")
    print("palindrome" if pal else "not palindrome")
    
    return sym,pal
print("akamaka")    
print("")
check_if_symmetric("akamaka")
print("")
print("----------")
print("wolfoloflow")
print("")
check_if_symmetric("wolfoloflow")
print("")
print("----------")
print("samtsam")
print("")
check_if_symmetric("samtsam")
print("")


                
        