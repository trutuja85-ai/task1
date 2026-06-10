open("pat4.txt","w").write("")
for i in range(4,0,-1):
    for j in range(i):
        print("*",end=" ")
        open("pat4.txt","w").write("*")
    print()
    open("pat4.txt","w").write("\n") 