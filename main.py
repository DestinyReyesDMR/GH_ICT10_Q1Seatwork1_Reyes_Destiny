# Seatwork 1 
from pyscript import display, document

first_name = 'Destiny' #String
last_name = 'Reyes' #String
age = 14 #Integer
height = 152 #Integer
countries_visit = ['Egypt', 'Morocco', 'South Korea'] #List
student_type = 'false' #Boolean
about_me = {'color':'navy blue', 'car_brand':'Porsche', 'shoe_size':'5', 'best_friends':['Vita','Chesca','MJ']} #Dictionary
favorite_fruits = set(['banana', 'watermelon', 'grapes']) #Set
days_of_week = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday') #Tuple


display(type(first_name), target="result")
display(f'Hi! My name is {first_name} {last_name}. I am {age} years old. My height is {height} cm. And here are some fun facts about me: <br> <br> Some countries Ive been wanting to visit are {", ".join(countries_visit)}.<br> <br> Am I a new student? {student_type}. <br> <br> Here are some things about me: <br> - Favorite color: {about_me["color"]} <br> - Car brand: {about_me["car_brand"]} <br> - Shoe size: {about_me["shoe_size"]} <br> - Best friends: {", ".join(about_me["best_friends"])} <br> <br> My favorite fruits are: {", ".join(favorite_fruits)}. <br> <br> Days of the week: {", ".join(days_of_week)}.', target="result")
document.getElementById('result').innerHTML = f'Hi! My name is {first_name} {last_name}. I am {age} years old. My height is {height} cm. And here are some fun facts about me: <br> <br> Some countries Ive been wanting to visit are {", ".join(countries_visit)}. <br> <br> Am I a new student? {student_type}. <br> <br> Here are some things about me: <br> - Favorite color: {about_me["color"]} <br> - Car brand: {about_me["car_brand"]} <br> - Shoe size: {about_me["shoe_size"]} <br> - Best friends: {", ".join(about_me["best_friends"])} <br> <br> My favorite fruits are: {", ".join(favorite_fruits)}.<br> <br> Days of the week: {", ".join(days_of_week)}.'