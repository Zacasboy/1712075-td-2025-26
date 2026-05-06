import math
import random

p=4162793687233906157
a=  5820469782808339407

Int64=9223372036854775806-1

max_unicode=int(3*math.pow(16,4)+2*math.pow(16,3)+3*math.pow(16,2)+10*16+16-1)
# max_unicode=205743
list_unicode_divisors=[1,3,68581,max_unicode]

def isPrime(x):
    u=int(math.sqrt(x))
    for y in range(2,u+1):
        if(x%y== 0):
            print("apanhado=",y)
            return False
    return True

def hasInverseUnique(x):
    g=0
    for x_inv in range(1,max_unicode):
        if (x_inv*x)%max_unicode==1:
            g=g+1
            #print("inv_w= ",x_inv)
    if g==1:
        return True
    else:
        return False

def char_asciiTOint(t):
    return ord(t)
def exponential(a,u,p):
    return int(math.pow(a,u))%p
def intTOunicode_char(t):
    return chr(t)
cipher_unicode = ""
chp=[]
orig=[]
u=input("Can you please introduce the key (a,p)? -->S|s ")
if u=='S' or u=='s':
    while True:
        p=int(input("p= "))
        if isPrime(int(p)):
            break
    a=int(input("\na= "))
    #w = random.randint(1, Int64)

    cipher_w=-1
    inv_w=-1
    while True:
        cipher_w = random.randint(1, 1000)
        r=(cipher_w+p)%max_unicode
        if hasInverseUnique(r):
            #print("r= ",r,", w= ",w,",","w+p= ",(w+p))
            break;
    word = input("Introduce the message, m: ")

    for x in range(0,len(word)):
        #print("x",word[x])
        t=word[x]
        u=char_asciiTOint(t)
        try:
            y=exponential(a,u,p)
            z=((cipher_w+p)*y) %max_unicode
            v=intTOunicode_char(z)
            orig.append(t)
            #print("u= ",u,", y= ", y,", z= ", z,", v= ", v)
            chp.append(v)
            cipher_unicode=cipher_unicode+v
        except:
            #print("overflow error")
            break

print("cipher=(cipher_w=",cipher_w, ", cipher_unicode= ",cipher_unicode,")")
#print("cipher= ",chp)
#print("original= ",orig)