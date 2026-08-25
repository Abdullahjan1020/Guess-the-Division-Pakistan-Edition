import turtle

import pandas

screen = turtle.Screen()
screen.title("Pakistan Division Game")
image = "blank_pak_divisions_img.gif"
screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("pak_divisions.csv")
all_divisions = data.division.to_list()
guessed_divisions = []

while len(guessed_divisions) < 30:
    answer_division = screen.textinput(title=f"{len(guessed_divisions)}/50 Divisions Correct", 
                                       prompt="What's another division name?").title()
    if answer_division == "Exit":
        missing_divisions = []
        for division in all_divisions:
            if division not in guessed_divisions:
                missing_divisions.append(division)
        new_data = pandas.DataFrame(missing_divisions)
        new_data.to_csv("Divisions_to_learn.csv")
        break
    if answer_division in all_divisions:
        guessed_divisions.append(answer_division) 
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        division_data = data[data.division == answer_division]
        division = division_data.iloc[0]
        t.goto(int(division.x), int(division.y))
        t.write(answer_division)

