import tkinter as tk
import random
from PIL import Image , ImageTk

# tkinter => it is used to create the GUI (the app window, button, label, etc)
# PIL.Image and ImageTk => helps us load and show img file (dice pics)
# random => it is used to roll the dice by generating random num from 1 to 6

root = tk.Tk()
# this creates the main window of the app
root.title('Dice Game')
# it sets the window title at the top
root.configure(bg='#f2f2f2')
# it sets the bg color of the entire window

dice_images = ['images/dice1.jpg',
                'images/dice2.jpg',
                'images/dice3.jpg',
                'images/dice4.jpg',
                'images/dice5.jpg',
                'images/dice6.jpg']
# we store the file path of dice images in a list

default_image = ImageTk.PhotoImage(Image.open('images/dice6.jpg'))
# this line loads a default img of dice =>num 6
# its show at the start before the dice is rolled

heading = tk.Label(root,text='Click "Roll Dice" to play',font=('Arial',20),bg='#f2f2f2',fg='#333')
heading.pack(pady=20)
# this creates a heading label
# it shows a msg like click roll dice to play
# pady=20 => it will add space above and below the text

frame = tk.Frame(root,bg='#f2f2f2')
frame.pack()
# we create a frame , like a box to organise the player dice side by side

p1_label = tk.Label(frame,text='Player 1',font=('Arial',14),bg='#f2f2f2')
p1_label.grid(row=0,column=0)
p1_img = tk.Label(frame,image = default_image)
p1_img.grid(row=1,column=0,padx=20)
# shows player 1 text and their dice image below it
# grid => used to arrange elements in table like structure , row = 0 = label , rows = 1 = img

p2_label = tk.Label(frame,text='Player 2',font=('Arial',14),bg='#f2f2f2')
p2_label.grid(row=0,column=1)
p2_img = tk.Label(frame,image = default_image)
p2_img.grid(row=1,column=1,padx=20)

def roll_dice():
    r1 = random.randint(1,6)
    r2 = random.randint(1,6)
    # this function rolls 2 dice
    img1 = ImageTk.PhotoImage(Image.open(dice_images[r1-1]))
    img2 = ImageTk.PhotoImage(Image.open(dice_images[r2-1]))
    # we load the correct dice img for both players based on a random num
    # we use r1-1 because list index in python start at 0
    p1_img.config(image=img1)
    p1_img.image = img1
    p2_img.config(image=img2)
    p2_img.image = img2
    # here we update the dice image for both players

    if r1>r2:
        heading.config(text='Player 1 Wins!')
    elif r2>r1:
        heading.config(text='Player 2 Wins!')
    else:
        heading.config(text='Draww!')

roll_button = tk.Button(root,text='Roll Dice 🎲',font=('Arial',16),bg='darkblue',fg='white',command=roll_dice)
roll_button.pack(pady=20)
# button labelled roll dice
# when click , it calls the roll dice function
# command = roll_dice => links button to our function
root.mainloop()

