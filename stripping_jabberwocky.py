def removeprefix(string: str, prefix: str) -> str:
    if string.startswith(prefix):
        return string[len(prefix):]
    else:
        return string[:]  # Return a copy of `string`.


def removesuffix(string: str, suffix: str) -> str:
    if suffix and string.endswith(suffix):  # suffix='' should not call string[:-0]
        return string[:-len(suffix)]
    else:
        return string[:]

# twas_removed = first.removeprefix("'Twas")
twas_removed = removeprefix(first, "'Twas")
print(twas_removed)
# toves_removed = first.removesuffix('toves')
toves_removed = removesuffix(first, 'toves')
print(toves_removed)




filename="jabberwocky.txt"
with open(filename) as poem:
    first=poem.readline().rstrip()

print(first)    

char="'"
no_apostrophe=first.strip(char)
print(no_apostrophe)

#strip removes frpm left and right both 
char="'Twas ev"
no_apostrophe1=first.strip(char)
print(no_apostrophe1)

#Elaborate

for charecter in first:
    if charecter in char:
        print(f"Removing:{charecter}")

    else:
        break    

#run backwards

for charecter in first[::-1]:
    if charecter in char:
        print(f"Removing:{charecter}")

    else:
        break       

print('*' * 80)  

#Remove prefix
#Remove suffix
#Available after the version 3.9

