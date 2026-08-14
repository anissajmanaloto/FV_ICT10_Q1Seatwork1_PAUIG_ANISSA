# Seatwork 1 
from pyscript import display, document


fullname = 'Anissa Manaloto'  # string
age1 = 15  # integer
height1 = 6.7  # float
countries_togo = ['Japan', 'Switzerland', 'New Zealand']  # list
student_type = False  # booleon
sample_facts = {"Color": "Yellow", "car_brand":"Jeep", "shoe_size": 35, "best_friend": "My eight cats"}  # dictionary
fav_fruits = set(['Pomelo', 'Lemon', 'Apple', 'Banana', 'Avocado'])  # set
daysof_week = ('Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday')  # tuple

display(f'Hi! My name is {fullname}. I am {age1} years old with a height of {height1}. Some countries I wanna go to in the future are {countries_togo}. I am a new student in OB Montessori? {student_type}. Some facts about me are {sample_facts}. My top five favorite fruits are {fav_fruits}. Lastly, here are the days of the week {daysof_week}.' ,target='result')

document.getElementById('result').innerHTML = f'Hi! My name is <i>{fullname}</i>. <br><br> I am <i>{age1}</i> years old with a height of <i>{height1}</i>. <br><br> Some countries I wanna go to in the future are: <i>{countries_togo}</i>. <br><br> I am a new student in OB Montessori?: <i>{student_type}</i>. <br><br> Some facts about me are: <i>{sample_facts}</i>. My top five favorite fruits are <i>{fav_fruits}</i>. <br><br> Lastly, here are the days of the week: <i>{daysof_week}</i>.'

