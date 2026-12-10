# Shakur Braswell
# December 10, 2026
# P3HW2_BraswellShakur.py
# Use turtle and loops to draw a square and a triangle





#Import the library
import turtle           
win = turtle.Screen()      
pen = turtle.Turtle()    

#Create the turtle window and drawing object
win = turtle.Screen() 
win.title("Square and Triangle")     
pen = turtle.Turtle()

#Set turtle options
pen.pensize(5)
pen.pencolor("purple")
pen.shape("arrow")

#Code to draw the square
for side in range(4):      
    pen.forward(100)          
    pen.left(90)

#Move arrow back up to the left corner of the square
pen.left(90)
pen.forward(100)
pen.left(90)

#Draw the triangle roof
pen.right(120)
pen.forward(100)
pen.right(120)
pen.forward(100)


    

# end commands
win.mainloop()             # Wait for user to close window


         
        
