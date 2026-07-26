def word_counter():
    text=input("enter a senetence:")
    words=text.split()
    print(f"word count:{len(words)}")
    print(f"character count:{len(text)}")
word_counter()