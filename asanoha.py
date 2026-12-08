import turtle

def asanoha_help(t, side, n):
    '''draws asanoha element, start: East, end: East'''
    five = side / (4 * n)
    six = 6 * five / 5
    three = six / 2
    
    start_x, start_y = t.xcor(), t.ycor()
    t.right(90)
    t.forward(five)
    t.left(90)
    t.forward(six)
    t.goto(start_x + 3 * three, start_y)
    t.goto(start_x, start_y - five)
    t.goto(start_x + three, start_y)
    t.goto(start_x + 3 * three, start_y)
    t.setheading(270)
    t.forward(five)
    t.penup()
    t.setheading(0)
    t.goto(start_x, start_y)
    t.pendown()

def asanoha_help_mirrored(t, side, n):
    '''draws mirrored asanoha element, start: East, end: East'''
    five = side / (4 * n)
    six = 6 * five / 5
    three = six / 2
    start_x, start_y = t.xcor(), t.ycor()
    
    t.left(90)               
    t.forward(five)
    t.right(90)              
    t.forward(six)
    t.goto(start_x + 3 * three, start_y)
    t.goto(start_x, start_y + five)      
    t.goto(start_x + three, start_y)
    t.goto(start_x + 3 * three, start_y)
    t.setheading(90)         
    t.forward(five)
    t.penup()
    t.setheading(0)
    t.goto(start_x, start_y)
    t.pendown()
    
def asanoha1(t, side, n):
    '''Draws 1 module of the asanoha pattern on a 2x4 grid (2 cols, 4 rows)'''
    five = side / (4 * n)
    six = 6 * five / 5
    three = six / 2 
    start_x, start_y = t.xcor(), t.ycor()
    
    for i in range(4):
        for j in range(2):
            x = start_x + j * 3 * three
            if (i + j) % 2 == 0:
                y = start_y - i * five
                t.penup()
                t.goto(x, y)
                t.setheading(0)
                t.pendown()
                asanoha_help(t, side, n)
            else:
                y = start_y - (i + 1) * five
                t.penup()
                t.goto(x, y)
                t.setheading(0)
                t.pendown()
                asanoha_help_mirrored(t, side, n)
    t.penup()
    t.goto(start_x, start_y)
    t.setheading(0)
    t.pendown()

def asanoha(t, side, n):
    '''Draws a 2x2 square of asanoha1 modules'''
    five = side / (4 * n)
    six = 6 * five / 5
    three = six / 2

    mod_w = 2 * (3 * three)  
    mod_h = 4 * five
    
    start_x, start_y = t.xcor(), t.ycor()
    for row in range(n):
        for col in range(n):
            t.penup()
            t.goto(start_x + col * mod_w, start_y - row * mod_h)
            t.setheading(0)
            t.pendown()
            asanoha1(t, side, n)
    t.penup()
    t.goto(start_x, start_y)
    t.setheading(0)
    t.pendown()

bg = turtle.Screen()
bg.tracer(0)
t = turtle.Turtle()
t.speed(0)

asanoha(t, 800, 5)

bg.update()

    
