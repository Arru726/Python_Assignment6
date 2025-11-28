def string_functions_demo():
    text = " Hello Python World "

    print("Original text:", text)

    stripped_text = text.strip()
    print("After strip():", stripped_text)

    lower_text = stripped_text.lower()
    print("After lower():", lower_text)

    upper_text = stripped_text.upper()
    print("After upper():", upper_text)

    replaced_text = stripped_text.replace("Python", "Beginner")
    print("After replace():", replaced_text)

    split_text = stripped_text.split()
    print("After split():", split_text)

    starts = stripped_text.startswith("Hello")
    print("Starts with 'Hello'? :", starts)

    ends = stripped_text.endswith("World")
    print("Ends with 'World'? :", ends)

string_functions_demo()
