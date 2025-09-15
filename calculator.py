from tkinter import *

s=Tk()
s.title("hello")
s.config(bg="red")

box=Entry()
box.grid(row=0,column=0,sticky="nsew")

def hey(value):
    current = box.get()         # get current text
    box.delete(0, END)          # clear it
    box.insert(0, current + str(value))  # append new value

# Function():tion to clear the box
def clear():
    box.delete(0, END)

def add_current(value_to_add):
    current = box.get()  # text from Entry
    if current.isdigit():  # convert to integer
        result = int(current) + value_to_add
        box.delete(0, END)
        box.insert(0, str(result))

def set_operator(op):
    global first_num, operator
    if box.get().isdigit():
        first_num = int(box.get())
        operator = op
        box.delete(0, END)
def calculate():
    global first_num, operator
    if box.get().isdigit() and first_num is not None and operator is not None:
        second_num = int(box.get())
        if operator == "+":
            result = first_num + second_num
        elif operator == "-":
            result = first_num - second_num
        elif operator == "*":
            result = first_num * second_num
        elif operator == "/":
            result = first_num / second_num
        box.delete(0, END)
        box.insert(0, str(result))
        first_num = None
        operator = None


    

btn1=Button(s,text="A/C",command= lambda:clear())
btn1.grid(row=1,column=0,sticky="nsew")

btn2=Button(s,text="+/-",command=lambda:hey(2))
btn2.grid(row=1,column=1,sticky="nsew")

btn3=Button(s,text="%",command=lambda:hey(2))
btn3.grid(row=1,column=2,sticky="nsew")
btn4=Button(s,text="/",command=lambda: set_operator("/"))
btn4.grid(row=1,column=3,sticky="nsew")

#2
btn21=Button(s,text="7",command=lambda:hey(7))
btn21.grid(row=2,column=0,sticky="nsew")

btn22=Button(s,text="8",padx=2, pady=2,command=lambda:hey(8))
btn22.grid(row=2,column=1,sticky="nsew")

btn23=Button(s,text="9",padx=2, pady=2,command=lambda:hey(9))
btn23.grid(row=2,column=2,sticky="nsew")
btn24=Button(s,text="%",padx=2, pady=2,command=lambda:hey(2))
btn24.grid(row=2,column=3,sticky="nsew")

#3
btn31=Button(s,text="4",padx=2, pady=2,command=lambda:hey(4))
btn31.grid(row=3,column=0,sticky="nsew")

btn32=Button(s,text="5",padx=2, pady=2,command=lambda:hey(5))
btn32.grid(row=3,column=1,sticky="nsew")

btn33=Button(s,text="6",padx=2, pady=2,command=lambda:hey(6))
btn33.grid(row=3,column=2,sticky="nsew")
btn34=Button(s,text="-",padx=2, pady=2,command=lambda: set_operator("-"))
btn34.grid(row=3,column=3,sticky="nsew")


#4
btn41=Button(s,text="1",padx=2, pady=2,command=lambda:hey(1))
btn41.grid(row=4,column=0,sticky="nsew")

btn42=Button(s,text="2",padx=2, pady=2,command=lambda:hey(2))
btn42.grid(row=4,column=1,sticky="nsew")

btn43=Button(s,text="3",padx=2, pady=2,command=lambda:hey(3))
btn43.grid(row=4,column=2,sticky="nsew")
btn44=Button(s,text="+",padx=2, pady=2,command=lambda: set_operator("+"))
btn44.grid(row=4,column=3,sticky="nsew")


#5
btn31=Button(s,text="*",padx=2, pady=2,command=lambda: set_operator("*"))
btn31.grid(row=5,column=0,sticky="nsew")

btn32=Button(s,text="0",padx=2, pady=2,command=lambda:hey(0))
btn32.grid(row=5,column=1,sticky="nsew")

btn33=Button(s,text=".",padx=2, pady=2,command=lambda:hey(2))
btn33.grid(row=5,column=2,sticky="nsew")
btn34=Button(s,text="=",padx=2, pady=2,command=calculate)
btn34.grid(row=5,column=3,sticky="nsew")


s.mainloop()


