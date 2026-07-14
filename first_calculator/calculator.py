# Addition
# first_num = float(input("enter your first number for Additon: "))
# second_num = float(input("enter your second number: "))
# print(first_num + second_num)

# # Subtraction
# first_num = float(input("enter your first number for subtraction: "))
# second_num = float(input("enter your second number: "))
# print(first_num - second_num)

# # Multiplication
# first_num = float(input("enter your first number multiplication: "))
# second_num = float(input("enter your second number: "))
# print(first_num * second_num)

# # Division
# first_num = float(input("enter your first number division: "))
# second_num = float(input("enter your second number: "))
# print(first_num / second_num)

# # Division
# first_num = float(input("enter your first number division: "))
# second_num = float(input("enter your second number: "))
# print(first_num / second_num)

# # Exponencial
# first_num = float(input("enter your first number exponencial: "))
# second_num = float(input("enter your second number: "))
# print(first_num ** second_num)


# Output: Python is awesom
# words_list = ['Python', 'is', 'awesome']
# sentence = " ".join(words_list)
# print(sentence)  

# # Output: 7
# text = "Hello, welcome to my world."
# print(text.find("welcome"))  

# print(text.find("pizza"))
# # Output: -1

# # Output: True
# text = "Data Science"
# print(text.startswith("Data"))  

# word1 = "Python"
# print(word1.isalpha())  
# # Output: True

# Output: False (because of the space and the number)
# word2 = "Python 3"
# print(word2.isalpha())  

# # Output: 2
# text = "I love apples, apple are my favorite fruit."
# print(text.count("apple"))  

# # Output: Python is awesome
# words_list = ['Python', 'is', 'awesome']
# sentence = " ".join(words_list)
# print(sentence)  

# Output: ['apple', 'banana', 'cherry']
# fes = "apple,banana,cherry"
# print(fes.split(",")) 


def addition():
    val1 = int(input("Enter val1: "))
    val2 = int(input("Enter val2: "))
    print(val1 + val2)

def subtraction():
    val1 = int(input("Enter val1: "))
    val2 = int(input("Enter val2: "))
    print(val1 - val2)

def multiplication():
    val1 = int(input("Enter val1: "))
    val2 = int(input("Enter val2: "))
    print(val1 * val2)

def Division():
    val1 = int(input("Enter val1: "))
    val2 = int(input("Enter val2: "))
    print(val1 / val2)

def landing_page():
    while True:
        print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. exit")
    
        user = input("Enter your choice: ")
        if user == "1":
            addition()
    
        elif user == "2":
            subtraction()
    
        elif user == "3":
            multiplication()
    
        elif user == "4":
            Division()
    
        elif user == "5":
            break
landing_page()