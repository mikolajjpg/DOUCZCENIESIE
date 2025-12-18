text = "Ala ma kota a kot ma Ale"
space = " "
space_count = 0
index = len(text)-1

while index >= 0:
    if text[index] in space:
        space_count -= 1
    index -= 1

space_count = space_count*-1

print(f'The number of spaces in the text is: {space_count}')
