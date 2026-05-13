import turtle
#fa zold lombja liza
#háttér, fa szár Barnus
#fa torzse
turtle.bgcolor("skyblue")
turtle.fillcolor("brown")
turtle.begin_fill()
turtle.forward(50)
turtle.left(90)
turtle.forward(200)
turtle.left(90)
turtle.forward(50)
turtle.left(90)
turtle.forward(200)
turtle.end_fill()
turtle.right(180)
turtle.forward(200)
turtle.right(90)
turtle.forward(25)
turtle.left(90)
turtle.penup()
turtle.forward(50)
turtle.pendown()
turtle.right(90)

#fa lombja
turtle.fillcolor("green")
turtle.begin_fill()
turtle.color("green")
turtle.circle(100)
turtle.penup()
turtle.left(90)
turtle.pendown()
turtle.circle(100)
turtle.penup()
turtle.left(190)
turtle.pendown()
turtle.circle(100)


turtle.end_fill()


turtle.done()