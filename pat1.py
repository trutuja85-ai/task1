open("pat1.txt","w").write("")
for i in range(1,6):
    for j in range(i):
        print("*",end=" ")
        open("pat1.txt","a").write("*")
    print()
    open("pat1.txt","a").write("\n")