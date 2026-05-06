import math
import random

p=4162793687233906157
a=  5820469782808339407

Int64=9223372036854775806-1

max_unicode=int(3*math.pow(16,4)+2*math.pow(16,3)+3*math.pow(16,2)+10*16+16-1)
# max_unicode=205743
list_unicode_divisors=[1,3,68581,max_unicode]
print("max_unicode= ",max_unicode)
def isPrime(x):
    u=int(math.sqrt(x))
    for y in range(2,u+1):
        if(x%y== 0):
            return False
    return True

def char_asciiTOint(t):
    return ord(t)
def exponential(a,u,p):
    return int(math.pow(a,u))%p
def intTOunicode_char(t):
    return chr(t)
message = ""
u=input("Can you please introduce the key (a,p)? -->S|s ")
if u=='S' or u=='s':
    while True:
        p=int(input("p= "))
        if isPrime(p):
            break
    a=int(input("\na= "))
    #w = random.randint(1, Int64)
    #w = random.randint(1, 1000)
    word = input("Introduce the cipher_unicode: ")
    w = int(input("Introduce the chipher_w: "))
    w=(w+p)%max_unicode
    inv_w=-1
    msg=[]
    for u in range(1,max_unicode):
        r=(u*w)%max_unicode
        if r==1:
            inv_w=u
            break

    for x in range(0,len(word)):
        #print("x=",word[x])
        t=word[x]
        u1=ord(t)
        u2=inv_w*u1
        u = u2 % max_unicode
        try:
            z=u%p
            for t in range(1,128):
                if z==int(math.pow(a,t))%p:
                    #print("w-p= ", w - p, ",w= ", w, ",inv_w= ", inv_w, ",t= ", t, ",u= ", u, ", z=", z)
                    msg.append(chr(t))
                    message=message+chr(t)
        except:
            print("overflow error")
            break

print("message: ",message)
#print("message: ",msg)