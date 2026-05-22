from turtle import Screen
from snake import Snake
from food import Food
from score import Score
import time

screen = Screen()
screen.setup(800,700)
screen.title("Snake Game")
screen.bgcolor("black")
screen.tracer(0)

snake = Snake()
food = Food()
score = Score()

Game_on = True
while Game_on:
    snake.move()
    screen.update()
    time.sleep(0.1)
    screen.listen()

    screen.onkey(snake.up,"Up")
    screen.onkey(snake.down,"Down")
    screen.onkey(snake.right,"Right")
    screen.onkey(snake.left,"Left")

    if snake.head.distance(food) < 15:
        food.appear()
        snake.extend()
        score.increase_score()

    if snake.head.xcor() > 380 or snake.head.xcor() < -380 or snake.head.ycor() > 330 or snake.head.ycor() < -330:
        Game_on = False
        score.game_over()
    
    for segment in snake.turtles[:-1]:
        if snake.head.distance(segment) < 10:
            Game_on = False
            score.game_over()







screen.exitonclick()
