# first_name = 'Corey'
# last_name = 'Schafer'

# sentence = 'My name is {} {}'.format(first_name, last_name)
# print(sentence)
                    
                   # OR

# sentence = f'My name is {first_name.upper()} {last_name.upper()}'
# print(sentence)


#


# person = {'name': 'Jenn', 'age': 23}

# sentence = 'My name is {} and I am {} years old'.format(person['name'],person['age'])
# print(sentence)

# sentence = f'My name is {person['name']} and I am {person['age']} years old'
# print(sentence)



#


# calculation = f'4 times 11 is equal to {}'
# print(calculation)



#



# for n in range(1, 11):
#     sentence = f"The value is {n}"
#     print(sentence)



#



from datetime import datetime

birthday = datetime(2006,12,5)

sentence = f'Jenn has a birthday on {birthday: %B %d, %Y}'
print(sentence)