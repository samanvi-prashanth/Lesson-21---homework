test_dict = {'Codingal':3,'is':2,'best':2,'for':2,'Coding':1}
count = {}
for val in test_dict.values() :
    if val in count :
        count[val] += 1
    else :
        count[val] = 1
print(count)