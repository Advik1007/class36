n=int(input("ENTER NUMBER OF ROWS"))
num=1
for r in range(0,n): 
    for c in range(0,r+1):
       print(f"{num}",end="")
       num+=1
    
    print()