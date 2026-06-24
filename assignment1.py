def hello():
    return "Hello!"

def greet(name):
    return hello()[:5] + ", " + str(name) + "!"

def calc(first_number, second_number, operation = "multiply"):
    if second_number == 0 and (operation == "divide" or operation=="int_divide"):
         return "You can't divide by 0!"
    
    try:
        first_number = float(first_number)
        second_number = float(second_number)
        match operation:
            case "add":
                return first_number + second_number
            case "subtract":
                return first_number - second_number
            case "multiply":
                return first_number * second_number
            case "divide":
                return first_number / second_number
            case "modulo":
                return first_number % second_number
            case "int_divide":
                return first_number // second_number
            case"power":
                return first_number ** second_number            
    except ZeroDivisionError:
        return "You can't divide by 0!"
    except ValueError:
        return f"You can't {operation} those values!"
    
def data_type_conversion(value, type):
    try:
         match type.lower():
            case "float":
                return float(value)
            case "int":
                return int(value)
            case "str":
                return str(value)
            case _:
                return f"Type {type} not allowed"
    except:     
        return f"You can't convert {value} into a {type}."

def grade(*args):
    
    try:
        total_of_grades = sum(args)
        number_of_grades = len(args)
        average_grade = total_of_grades/number_of_grades
        if average_grade >= 90:
            return "A"
        elif average_grade < 90 and average_grade >= 80:
            return "B"
        elif average_grade < 80 and average_grade >= 70:
            return "C"
        elif average_grade < 70 and average_grade >= 60:
            return "C"
        else:
            return "F"
    except: 
        return "Invalid data was provided."
    
def repeat(string_value, count):
    return_value=  ""
    for i in range(count):
        return_value += string_value
    return return_value  

def student_scores(args, **kwargs):
    high_score=0
    student_name=""
    if args == "best":
        for key, value in kwargs.items():
            if value > high_score:
                high_score = value
                student_name = key
        return student_name 
    if args == "mean":
        total_grades = sum(kwargs.values())
        number_of_grades = len(kwargs)
        return total_grades / number_of_grades

def titleize(string):
    string_token = string.split(" ")    
    list_of_words = ["a", "on", "an", "the", "of", "and", "is", "in"]
    for count in range(len(string_token) - 1):
        if string_token[count] not in (list_of_words):
            string_token[count] = string_token[count].capitalize()
    string_token[0] = string_token[0].capitalize()
    string_token[len(string_token)-1] = string_token[len(string_token)-1].capitalize()
    return " ".join(string_token)

def hangman(secret, guess):
    secret = list(secret)
    answer = ["_"] * len(secret)
    guess = list(guess)
    for g in guess:
        for i, s in enumerate(secret):
            if g == s:
                answer[i] = g
    return "".join(answer)

def pig_latin(sentence):
    list_of_vowels = "aeiou"
    result = []
    words = sentence.split()
    for word in words:
        if word[0] in list_of_vowels:
            result.append(word + "ay")
            continue
        if word.startswith("qu"):
            result.append(word[2:] + "quay")
            continue
        i = 0
        while i < len(word) and word[i] not in list_of_vowels:
            if word[i:i+2] == "qu":
                i += 2
                break
            else:
                i += 1
        result.append(word[i:] + word[:i] + "ay")        
    return " ".join(result)  