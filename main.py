# Seatwork 1
from pyscript import display, document


fullname = 'Rodolfo Castillo Lao III'  # String

age1 = 15  # Integer

height1 = 165.1  # Float

dream_destinations = ["Canada", "Italy", "South Korea"]  # List

student_type = False  # Boolean

dictionary = {'color': 'Beige',  'car_brand': 'Jetour',   'shoe_size': '8',   'best_friend': 'Raven Saquing M. Coronel'}  
# Dictionary

favorite_fruits = {'Poncan', 'Santol', 'Atis', 'Mango', 'Apple'}  # Set

days_of_the_week = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')  # Tuple


display(
    f'Hello! My name is {fullname}. I am {age1} years old. '
    f'My height is {height1} cm. '
    f'I want to visit {dream_destinations}. '
    f'My student type is {student_type}. '
    f'My favorite color is {dictionary["color"]}, '
    f'my dream car brand is {dictionary["car_brand"]}, '
    f'my shoe size is {dictionary["shoe_size"]}, '
    f'and my best friend is {dictionary["best_friend"]}. '
    f'My favorite fruits are the following: {favorite_fruits}. '
    f'The days of the week are {days_of_the_week}.',
    target='result'
)

document.getElementById('result').innerHTML = f'''
Hello! My name is <i>{fullname}</i>. I am <i>{age1}</i> years old.<br>
My height is <i>{height1} cm</i>.<br>
I want to visit the following countries: <i>{dream_destinations}</i>.<br>
It is <i>{student_type} that I'm from another school</i>.<br>
My favorite color is <i>{dictionary["color"]}</i>, 
my dream car brand is <i>{dictionary["car_brand"]}</i>, 
my shoe size is <i>{dictionary["shoe_size"]}</i>, 
and my best friend is <i>{dictionary["best_friend"]}</i>.<br>
My favorite fruits are the following: <i>{favorite_fruits}</i>.<br>
The days of the week are <i>{days_of_the_week}</i>.
'''