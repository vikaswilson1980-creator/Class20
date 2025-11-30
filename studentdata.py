studentdata = {"ID1":{"Name":["Sara"],"Class":["V"],"Subject":["English , Maths , Science"]},
               "ID2":{"Name":["Gatik"],"Class":["IX"],"Subject":["English , Maths , Science"]},
               "ID3":{"Name":["Pragati"],"Class":["VIII"],"Subject":["English , Maths , Science"]},
               "ID4":{"Name":["Arnav"],"Class":["IX"],"Subject":["English , Maths , Science"]},
               "ID5":{"Name":["Aryan"],"Class":["VIII"],"Subject":["English , Maths , Science"]},}
Result={}
for key,value in studentdata.items():
    if value not in Result.values():
        Result[key]=value
print(Result)