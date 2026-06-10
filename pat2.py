open("pat2.txt","w").write("")
for i in range(4):
    for j in range(4):
        print("#",end=" ")
        open("pat2.txt","a").write("#")
    print()
    open("pat2.txt","a").write("\n")