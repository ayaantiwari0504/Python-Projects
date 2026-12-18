n  = input("Do you want to code or decode. Answer in code/decode.").lower()
if n == 'code':


    a = input("Enter a word to translate in secret language: ")
    if a == "":
        print("You didn't enter any word.")

    import string

    if any(ch in string.punctuation or ch.isdigit() for ch in a):
        print("Enter a word without symbols or digits.")
        raise ValueError("Invalid input: word contains symbols or digits.")
    import random
    if len(a) >= 3:
        shifted = a[1:] + a[0]
        prefix = "".join(random.choices(string.ascii_lowercase, k=3))
        suffix = "".join(random.choices(string.ascii_lowercase, k=3))
        result = prefix + shifted + suffix
    else:
        result = a.__reversed__

    print(result)
elif n == ("decode"):
    a = input("Enter a word to translate: ")
    if len(a)<9:
        body = a[3:-3]
        result = body[-1] + body[:-1]
        print(result)
        
    else:
        result = a[::-1]
else:
    raise ValueError("Error Answer in code or decode only.")
        


   
      
