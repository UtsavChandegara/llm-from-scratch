"""**Tasks**

1. **Name and age.** Store your name and age in two variables. Print one sentence: `My name is Utsav and I am 22 years old.` Use an f-string.
"""
"""name = input("Enter your name:")
age = int(input("Enter your age:"))
print(type(name),"is", type(age), "old.")
"""
"""
2. **Swap values.** Make `a = 10` and `b = 25`. Swap them so `a` is 25 and `b` is 10, then print both. Hint: Python can do it in one line (`a, b = b, a`), but first try it with a third temporary variable.
"""
a=10
b=25
a=a+b #35
b=a-b #35-25=10
a=a-b #a=35, b=10, 35-10=25
print("a=",a,"b=",b)


"""
3. **Rectangle.** Store `length = 12` and `width = 7`. Print the area and perimeter in a sentence like `Area is 84 and perimeter is 38.`
"""
length = 12
width = 7
area = length * width
perimeter = 2*(length+width)
print("Area is",area,"and perimeter is", perimeter)


# 4. **Temperature converter.** Store `celsius = 36.6`. Convert it to Fahrenheit (`F = C * 9/5 + 32`) and print it rounded to 1 decimal place using `round()`. Then print it again with the f-string format `{f:.1f}`.
C = 36.6
F = C * 9/5 + 32
f = round(F,1)
print(f)
print(f'{f:.1f}')


#5. **Division types.** Store `a = 17` and `b = 5`. Print `a / b`, `a // b`, and `a % b` on separate lines, each with a label. Write one comment above each line saying what the operator does.
a = 17
b = 5 
print(f'division:{a/b}')
print(f'floor division:{a//b}')
print(f'round up:{a%b}')


#6. **Type check.** Make four variables: an integer, a float, a string and a boolean (`True`). Print each value with its type using `type()`, like `42 is <class 'int'>`. Then try `"5" + 3` and read the error. Fix it by converting with `int()` or `str()`.
a = 4
b = 3.0
c = "utsav"
d = True
print(a,"is",type(a))
print(b ,"is",type(b))
print(c ,"is",type(c))
print(d ,"is",type(d))

e = int("5" + str(3))
print(e, "is", type(e))

#7. **String practice.** Store `text = "  Large Language Models  "`. Print it after each of these: `.strip()`, `.lower()`, `.upper()`, `.replace("Large", "Small")`, `len(text)`. Note which ones change the original (hint: none do).

text = " Large Language Models "
print(text.strip())
print(text.lower())
print(text.upper())
print(text.replace("Large", "Small"))
print(len(text))


#8. **Indexing and slicing a string.** Store `word = "tokenizer"`. Print the first letter, last letter, first 5 letters, last 3 letters, and the word reversed (`word[::-1]`). This is the same slicing you'll use on token lists in Chapter 2.
word = "tokenizer"
print(word[:1])
print(word[-1:])
print(word[:4:5])

#9. **Simple bill.** Store the item `"notebook"`, price `45.5`, and quantity `3`. Print a receipt in three lines using f-strings with the numbers aligned, for example `{price:>8.2f}`. Look up what `>8.2f` means and write it in a comment.


#10. **Mini input program.** Use `input()` to ask for the user's name and birth year, then print `Hello Utsav, you are about 22 years old.` Remember that `input()` always returns a string, so you must convert the year with `int()`. Calculate the age from the current year (2026).
name = input("Enter your name:")
birth_year = int(input("Enter your age:"))
age = 2026 - birth_year
print("Hello",name,", you are about",age,"years old")

"""


**Check yourself**

After the tenth task, answer these without running code:
- What does `7 // 2` give? What does `7 % 2` give?
- Why does `"5" + 3` fail?
- What is `"tokenizer"[2:5]`?"""