# تکالیف سوم پایتون


t= input("enter a sentence")
words = t.split()
count = {}
for words in words:
    if words in count:
        count[words] += 1
    else:
        count[words] = 1

print(count)   

print("--" * 30)

name = {}
name['Ali'] = '0912'
name ['Sara'] = '0935'
print(name) 
print(name['Ali'])
print(name['Sara'])
del name ['Sara']
print(name)


print("--" * 30)


m = {"a": 10, "b": 20, "c": 30}
total = 0 
for value in m.values():
    total += value
    
print(total)    

print("--" * 30)

n = {"ali": 17, "sara": 19, "reza": 15}
max_key = None
max_value = 0

for k,v in n.items():
    if v > max_value:
        max_value = v
        max_key = k

print(max_key)     

print("--" * 30)

asb =  {"a": 1, "b": None, "c": 3, "d": None}
for k in list(asb):
    if asb[k] is None:
        del asb[k]
print(asb)        

print("--" * 30)

A = {"Kian":26 , "Hossein":7 ,"Kamran": 1 , "Khorshid": 5 , "Fateme": 10}
for k,v in A.items():
    print(k , v)


print("--" * 30)    
language = {"variabe" : "a name that consists of words or numbers", "dictionary": "a collection of key value pairs","string":"a sequense of characters","errors":"some of mistakes in coding and we have type of errors in programming", "list":"a collection of items"}
for word in sorted(language):
    print(word, ":" , language[word])
