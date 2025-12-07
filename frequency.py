testdict={"Codingal":2,"is":2,"best":2,"for":2,"Coding":1}
print("The original dictionary:"+ str(testdict))
k=2
res=0
for key in testdict:
    if testdict[key]==k:
        print(k)
        res= res + 1
print("Frequency of k is:"+ str(res))