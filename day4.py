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



# from datetime import datetime

# birthday = datetime(1990,1,1)

# sentence = f'Jenn has a birthday on {birthday: %B %d, %Y}'
# print(sentence)


#






         






                              #   GENERATORS   #



                   #  Much more redable and it wont store the entire 
                      # data or any part of the data and also the memory will the approximately
                        # same before and after the running code or exectuion




# def square_numbers(nums):
#     result = [] 
#     for i in nums:                           
#         result.append(i*i)              #Without generators      
#     return result

# my_nums = square_numbers([1,2,3,4,5])
# print(my_nums)


#



# def square_numbers(nums):
#     for i in nums:
#         yield(i*i)                    #using generators we add "yield" keyword

# my_nums = square_numbers([1,2,3,4,5])

# for num in my_nums:
#     print(num)


#



# my_nums = (x * x for x in [1,2,3,4,5])

# print(my_nums)

# for num in my_nums:
#     print(num)



#









                         #  DECORATORS  #

                             #   a Decorator is just a function that takes another function
                                 #   as an argument adds somekind of functionality and then
                                    #returns another function.



# def outer_function(msg):
#     def inner_function():
#         print(msg)
#     return inner_function                      #this code is not belongs to decators.

# my_func = outer_function('Hi')
# bye_func = outer_function('bye')

# my_func()
# bye_func()




#




# def decorator_function(original_function):
#     def wrapper_function(*args, **kwargs):
#         print('wrapper executed this before {}'.format(original_function.__name__))
#         return original_function(*args, **kwargs)
#     return wrapper_function

# @decorator_function
# def display():
#     print('diaplay function ran')


# @decorator_function
# def display_info(name, age):
#     print('display_info ran with arguments ({}, {})'.format(name, age))
# display_info('John', 25)


# display()

# decorated_display = decorator_function(display)  #    when @decorator_function used no
                                                   #     no need of this 165 and 167 lines
# decorated_display()  #                                    we can usse 168 line instead.



#


print("\nHello man\n")


#

#Using decorator class#

# def decorator_function(original_function):
#     def wrapper_function(*args, **kwargs):
#         print('wrapper executed this before {}'.format(original_function.__name__))
#         return original_function(*args, **kwargs)
#     return wrapper_function

# class decorator_class(object):
#     def __init__(self, *args, **kwargs):
#         print('call method executed this before {}'.format(self.original_functin.__name__))
#         return self.original_function(*args, **kwargs)


# @decorator_function
# def display():
#     print('diaplay function ran')


# @decorator_function
# def display_info(name, age):
#     print('display_info ran with arguments ({}, {})'.format(name, age))
# display_info('John', 25)

# display()




#




def my_logger(orig_func):
    import logging
    logging.basicConfig(filename='{}.log'.format(orig_func.__name__), level=logging.INFO)

    def wrapper(*args, **kwargs):
        logging.info(
            'Ran with args: {}, and kwargs: {}'.format(args, kwargs))
        return orig_func(*args, **kwargs)

    return wrapper

def my_timer(orig_func):
    import time

    def wrapper(*args, **kwargs):
        t1 = time.time()
        result = orig_func(*args, **kwargs)
        t2 = time.time() - t1
        print('{} ran in: {} sec'.format(orig_func.__name__, t2))
        return result
    
    return wrapper



import time

@my_timer
@my_logger
def display_info(name, age):
    print('diaplay_info ran with argumnets ({}, {})'.format(name, age))

display_info('Hank', 30)
