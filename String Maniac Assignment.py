#Text Maniac Assignment
#Zebaniah Whitmore FA 2025


#Task 1
slogan = "PYTHON IS THE BEST LANGUAGE!"
slogan_lower=slogan.lower()
slogan_titile=slogan.title()
print(f"Lower: {slogan_lower} \nTitile: {slogan_titile}")

#task 2
quote = "Coding is like a puzzle, but with more coffee."
print(len(quote))
print(quote.count("o"))
q_list=quote.split()
print(f"Number of words = {len(q_list)}")

#task 3
text = "Python is a powerful and versatile language."
def check_for_word(word,text):
    if word in text:
        print(f"The word '{word}' is in the string {text}")
    else:
        print(f"The word '{word}' is NOT in the string {text}")

check_for_word('powerful',text)
check_for_word('C++',text)
print(text.find("versatile"))

#task 4
phrase = "Live and Learn"
print(phrase[:5])
print(phrase[9:])
print(phrase[::-1])

phrase1=phrase[:]
print(phrase1)
#slicing from beginning to end is useless in strings, but it can be helpful in lists, because slicing is how you can easily create a copy of a list.

#task 5
sentence = "Learning Python is fun and very rewarding."
sentence_l=sentence.split()
for x in sentence_l:
    if 'l' in x:
        print(x)
    
