# task 1 
text = "yash"
print(text.index("y"))
print(text.index("h"))
print(text.index("s"))

# task 2
username="yash"
print(username[0:3])
print(username[2:4])

# task 3
sentence = "i love whitecliffe"
print(sentence.upper())
print(sentence.lower())

# task 4
sentence = "    i love bachelor of applied computing technologies    "
print(sentence.lstrip())
print(sentence.rstrip())
print(sentence.replace("bachelor of applied computing technologies", "BACT"))

# task 5
sentence = "i am student"
print(sentence.find('a'))
print(sentence.count('a'))

# task 6 
text1 = "apple, banana, orange, strawberry, mango, pineapple"
print(text1.split(','))
print(" ".join({'apple', 'banana', 'orange', 'strawberry', 'mango', 'pineapple'}))