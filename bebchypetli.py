text= "Ala ma kota a kot ma Ale"
space = " "
space_count = 0
index = 0


while index < len(text):
    if text[index] in space:
        space_count += 1
    index += 1

print(f'THe number of spaces in the text is: {space_count}')

