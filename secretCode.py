word = input("enter word:")
choice = input("encode or decode (e/d):")
if choice=="e":
    if len(word)>=3:
        newword= word[1:]+word[0]
        codeword = "abc"+newword +"xyz"
        print("encoded word:",codeword)
    else:
        print(word[: : -1])

elif choice=="d":
    if len(word)<3:
        print(word[: :-1])
    else:
        temp=word[3:-3]
        if len(temp) == 0:
            print("Invalid encoded word")
        else:    
         decoded = temp[-1]+temp[:-1]
         print("decoded word",decoded)    


            

