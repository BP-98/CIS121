standards=int(input("what standards: "))
fails=int(input('how many failed: '))
score=['P','P','g','g','g']
pcount=0
aux=0
for p in score:
    if score[aux]=='p' or score[aux]=='P':
        pcount+=1
        aux+=1
print (pcount)
if fails>3 or standards<35:
    print('F')
else:
    if standards>=35 and standards<40:
        print('D') 
    elif standards>=40 and standards<=43:
        print('C')
    elif standards>=51 and standards<=53:
        print('A-')
    elif standards==57 and pcount>=len(score)/2:
        print('A+')
    elif standards>=53:
        print('A')
    elif fails>0:
        print('C')
    elif standards>=43 and standards<=45:
        print('C+')
    elif standards>=45 and standards<=47:
        print('B-')
    elif standards>=47 and standards<=49:
        print('B')
    elif standards>=49 and standards<=51:
        print('B-')
    else:
        print('Fail')


#non p variant
standards=int(input("what standards: "))
fails=int(input('how many failed: '))
if fails>3 or standards<35:
    print('F')
else:
    if standards>=35 and standards<40:
        print('D') 
    elif standards>=40 and standards<=43:
        print('C')
    elif fails>0:
        print('C')
    elif standards>=43 and standards<=45:
        print('C+')
    elif standards>=45 and standards<=47:
        print('B-')
    elif standards>=47 and standards<=49:
        print('B')
    elif standards>=49 and standards<=51:
        print('B-')
    elif standards>=51 and standards<=53:
        print('A-')
    elif standards>=53 and standards<=57:
        print('A')
    elif standards == 57:
        print('A+')
    else:
        print('Fail')
