import random
from turtle import Turtle, Screen

screen = Screen()
screen.setup(width=600, height=500)

colors = ["red", "orange", "cyan", "green", "blue", "purple"]
y_positions = [-100, -50, 0, 50, 100, 150]
all_turtles = []

for t in range(6):
    tim = Turtle(shape="turtle")
    tim.penup()
    tim.goto(x=-280, y=y_positions[t])
    tim.color(colors[t])
    all_turtles.append(tim)

user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color: ")
if user_bet:
    is_race_on = True

while is_race_on:
    for turtle in all_turtles:
        if turtle.xcor() > 280:
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print(f"You've won! The {winning_color} turtle is the winner!")
            else:
                print(f"You've lost! The {winning_color} turtle is the winner!")
        rand_distance = random.randint(0, 10)
        turtle.forward(rand_distance)



screen.exitonclick()