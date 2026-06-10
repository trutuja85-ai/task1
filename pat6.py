
open("pat6.txt","w").write("")
for i in range(1,5):
    for j in range(i):
        print("i",end=" ")
        open("pat6.txt","a").write(str(i)+" ")
    print()
    open("pat6.txt","a").write("\n")