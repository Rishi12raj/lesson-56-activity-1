
def hanoi(n,a,b,c,move=[0]):
    if n==1:
        move[0]+=1
        print("Move disc 1 from rod",a,"to rod",b)
        return
    hanoi(n-1,a,c,b)
    move[0]+=1
    print("Move disc",n,"from rod",a,"to rod",b)
    hanoi(n-1,c,b,a)
    return move[0]

n=4
count=hanoi(n,"A","C","B")
print(count)
#the total no. of moves in hanoi is = (2**n) -1