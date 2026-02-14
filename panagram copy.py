import string
# alphabet={}
# for i in string.ascii_lowercase:
#     alphabet[i]=0
# print(alphabet)
# sentence=input('Please enter your sentence here:').lower()
# for i in sentence:
#     if i in alphabet:
#         alphabet[i]+=1
# print(alphabet)
# count=0
# for i in alphabet:
#     if alphabet[i]>0:
#         count+=1

alphabet=set()
l=[1, 3, 7, 3]
l= set(l)
print (l)
sentence=input('Please enter your sentence here:').lower()
for i in sentence:
    if i.isalpha():
        alphabet.add(i) 
if len(alphabet)==26:
    print('Your sentence is a panagram.')
else:
    print('Your sentence is not a panagram.')