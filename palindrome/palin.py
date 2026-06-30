while True:
    user_input = input("enter any word to check if it's palindrome: ").lower()
    reversed_word = user_input[::-1]

    if user_input == reversed_word:
        print(f"{user_input} is a palindrome")
        
    elif user_input == "exit":
        break

    else:
        print(f"{user_input} is not a palindrome")
