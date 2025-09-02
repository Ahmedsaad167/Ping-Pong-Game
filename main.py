# Importing Modules
import turtle
from random import choice
from time import sleep
# Paddle Setting
class Paddle :
    def __init__(self, color, goto_width):
        self.color = color
        self.go_width = goto_width
        self.paddle = turtle.Turtle() # Create A Paddle
        self.paddle.speed(0) # Set The Speed Of The Animation
        self.paddle.shape("square") # Set The Shape Of The Paddle
        self.paddle.color(self.color) # Set The Color Of The Paddle
        self.paddle.shapesize(stretch_wid=8, stretch_len=0.4) # Set The Area Of The Paddle
        self.paddle.penup() # Stops The paddle For The Drawing Lines
        self.paddle.goto(self.go_width, 0) # Set The Postion Of The Paddle

    # Function To Raise The Paddle To The Top
    def up(self) :
        y = self.paddle.ycor() # Get The y-Coordinate Of The Paddle
        if y >= 200 :
            pass
        else :
            y += 50 # Increase 20 To The y-Coordinate
            self.paddle.sety(y) # Set The y Of The Paddle To The New y-Coordinate

    # Function To Lower The Paddle To The Down
    def down(self) :
        y = self.paddle.ycor()
        if y <= -200 :
            pass
        else :
            y -= 50 # Decrease 20 To The y-Coordinate
            self.paddle.sety(y)
    
    def ycor(self) :
        return self.paddle.ycor()
    
    def sety(self, y) :
        self.paddle.sety(y)

# Functions
def update_board() :
    score_board.clear()
    score_board.write(f"Player 1 : {score1} | Player 2 : {score2}", align="center", font=("Courier", 20, "normal"))

def again():
    global score1, score2, game_over
    if not game_over:
        return 
    win.clear()
    score1 = 0
    score2 = 0
    game_over = False
    update_board()
    ball.goto(0, 0)
    ball.dx = 0.7
    ball.dy = choice([0.7, -0.7])
    paddle1.sety(0)
    paddle2.sety(0)
    

# Windows Settings
window = turtle.Screen() # Create A Game Window
window.title("Ping Pong Game") # Title Of The Game
window.bgcolor("black") # Background Color Of The Game
window.setup(width=800, height=600) # Length and width of the game
window.tracer(0) # Stops The Window From Updating Automaticaly

win = turtle.Turtle()
win.speed(0)
win.hideturtle()
win.penup()

# Game Over flag
game_over = False

## Create The Objects
# paddle1
paddle1 = Paddle("blue", -350)

# paddle2
paddle2 = Paddle("red", 350)

# Ball
ball = turtle.Turtle() # Create A Ball
ball.speed(0) # Set The Speed Of The Animation
ball.shape("circle") # Set The Shape Of The Ball
ball.color("white") # Set The Color Of The Ball
ball.penup() # Stops The Ball For The Drawing Lines
ball.goto(0, 0) # Set The Postion Of The Ball
ball.dx = 0.7
ball.dy = 0.7

# Score
score1 = 0
score2 = 0
score_board = turtle.Turtle()
score_board.speed(0)
score_board.hideturtle()
score_board.color("white")
score_board.penup()
score_board.goto(0, 260)
score_board.write(f"Player 1 : {score1} | Player 2 : {score2}", align="center", font=("Courier", 20, "normal"))




# Keyboard Inputs
window.listen() # Tell The Window To Expect Keyboard Input
window.onkeypress(paddle1.up, "w") # When Pressing 'w' The Function 'paddle1.up()' Is Running
window.onkeypress(paddle1.down, "s") # When Pressing 's' The Function 'paddle1.down()' Is Running
window.onkeypress(paddle2.up, "Up") # When Pressing Up The Function 'paddle2.up()' Is Running
window.onkeypress(paddle2.down, "Down") # When Pressing Down The Function 'paddle2.down()' Is Running
window.onkeypress(again, "space")

# Main Game Loop
try:
    while True :
        window.update() # Updates The Screen Everytime The Loop Run

        if score1 >= 7 :
            win.clear()
            win.color("blue")
            win.goto(0, 0)
            win.write("Player 1 Win!", align="center", font=("Courier", 20, "normal"))
            ball.dx = 0
            ball.dy = 0
            game_over = True
        if score2 >= 7 :
            win.clear()
            win.color("red")
            win.goto(0, 0)
            win.write("Player 2 Win!", align="center", font=("Courier", 20, "normal"))
            ball.dx = 0
            ball.dy = 0
            game_over = True



        # Move The Ball
        ball.setx(ball.xcor() + ball.dx)
        ball.sety(ball.ycor() + ball.dy)

        # Border Check , Top Border = 300px, Botton Border = -300px, Right Border = 400px, Left Border = -400px
        if ball.ycor() > 290 :
            ball.sety(290)
            ball.dy *= -1
        
        if ball.ycor() < -290 :
            ball.sety(-290)
            ball.dy *= -1
        
        if ball.xcor() > 390 :
            score1 += 1
            update_board()
            ball.setx(390)
            ball.goto(0, 0)
            sleep(1)
            ball.dx *= -1
            ball.dy *= choice([1, -1])
            paddle1.sety(0)
            paddle2.sety(0)
        
        if ball.xcor() < -390 :
            score2 += 1
            update_board()
            ball.setx(-390)
            ball.goto(0, 0)
            sleep(1)
            ball.dx *= -1
            ball.dy *= choice([1, -1])
            paddle1.sety(0)
            paddle2.sety(0)

        if (ball.xcor() > 346 and ball.xcor() < 350) and (ball.ycor() < paddle2.ycor() + 100 and ball.ycor() > paddle2.ycor() - 100) :
                ball.setx(346)
                ball.dx *= -1

        if (ball.xcor() < -346 and ball.xcor() > -350) and (ball.ycor() < paddle1.ycor() + 100 and ball.ycor() > paddle1.ycor() - 100) :
                ball.setx(-346)
                ball.dx *= -1
except turtle.Terminator :
    print("Game closed.") # Print Message If The Game Is Closed
