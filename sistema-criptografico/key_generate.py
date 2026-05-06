import random
import time
import math
Int32=2147483647-1
Int64=9223372036854775806-1
Int64_p=2000
Int64_a=60

max_unicode=3*math.pow(16,4)+2*math.pow(16,3)+3*math.pow(16,2)+10*16+16-1

print("gerando um par de chaves")

def isPrime(x):
    global u
    u=int(math.sqrt(x))
    for y in range(2,u+1):
        if(x%y== 0):
            return False
    return True

def unicity_discrete_algorithm(u,a):
    for x in range(1,128):
        for y in range(1,128):
            if y==x:
                continue
            else:
                if int(math.pow(a,y))%u==int(math.pow(a,x))%u:
                    return False

    return True
def generate():
    count =0
    while count<1000:
        count=count+1
        u=random.randint(128, Int64_p)
        print("attempt ",count,": new number in primability verification: ", u)
        if isPrime(u):
            a = random.randint(1, Int64_a)
            if unicity_discrete_algorithm(u,a):
                print("######################################")
                print("key: (p,a)=(", u,",", a,")")
                return u
    if count==1000:
        print("prime not found in", count," attempts")
    return -1

inicio = time.time()
print("inicial-time: ",inicio)
generate()
fim = time.time()
print("end-time: ",fim)
print("duration: ",fim - inicio)