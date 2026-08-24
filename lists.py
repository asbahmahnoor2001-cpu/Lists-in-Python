#Activity1
empty_list = []
print(empty_list)
print(len(empty_list))

numbers = [1,2,3,4,5]
print(numbers)
print(len(numbers))

triples = [1,2,3] * 3
print(triples)
print(len(triples))

#Activity2
score = [34,62,55,23,17,99,67]
print(score[0])
print(score[-1])
print(score[2:6])
print(score[::-1])

#Activity3
def match_words(words):
    ctr = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            lst.append(word)
    print("List of words with first and last character same. \n")
    return ctr

count = match_words(['abc','cfc','xyz','aba','1221'])
print("Number of words having the first and last character same.",count)

#Activity4
L = [4,5,1,9,7,10,8]
print("Original List",L)

count = 0

for i in L:
    count += i

avg = count/len(L)

print("Sum:",count)
print("Average:",avg)

#sorting the elements of the list
L.sort()
print(L)

#printing the first element
print("Smallest ELement is:",L[0])
#printing the last element
print("Largest ELement is:",L[-1])
