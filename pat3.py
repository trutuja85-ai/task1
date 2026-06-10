open("pat3.txt","w").write("")
for i in range(1,5):
    for j in range(1,i+1):
        print(j,end=" ")
        open("pat3.txt","a").write("")
    print()
    open("pat3.txt","a").write("\n")