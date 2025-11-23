word = input("Please enter a word: ")
cha = input("Please enter the character you would like to find: ")
count = 0
i = 0
while (i <len(word)):
    if (word[i] == cha):
        count+=1
    i+=1
print(f"{cha} is repeated {count} times")