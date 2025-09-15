from tkinter import *

s=Tk()
s.title("hello")
s.config(bg="red")



btn1=Button(s,text="A/C",command="",)
btn1.grid(row=0,column=0,sticky="nsew")

btn2=Button(s,text="+/-",command="",)
btn2.grid(row=0,column=1,sticky="nsew")

btn3=Button(s,text="%",command="",padx=2, pady=2)
btn3.grid(row=0,column=2,sticky="nsew")
btn4=Button(s,text="/",command="",padx=2, pady=2)
btn4.grid(row=0,column=3,sticky="nsew")

#2
btn21=Button(s,text="7",padx=2, pady=2)
btn21.grid(row=1,column=0,sticky="nsew")

btn22=Button(s,text="8",command="",padx=2, pady=2)
btn22.grid(row=1,column=1,sticky="nsew")

btn23=Button(s,text="9",command="",padx=2, pady=2)
btn23.grid(row=1,column=2,sticky="nsew")
btn24=Button(s,text="%",command="",padx=2, pady=2)
btn24.grid(row=1,column=3,sticky="nsew")

#3
btn31=Button(s,text="4",padx=2, pady=2)
btn31.grid(row=2,column=0,sticky="nsew")

btn32=Button(s,text="5",command="",padx=2, pady=2)
btn32.grid(row=2,column=1,sticky="nsew")

btn33=Button(s,text="6",command="",padx=2, pady=2)
btn33.grid(row=2,column=2,sticky="nsew")
btn34=Button(s,text="-",command="",padx=2, pady=2)
btn34.grid(row=2,column=3,sticky="nsew")


#4
btn41=Button(s,text="1",command="",padx=2, pady=2)
btn41.grid(row=3,column=0,sticky="nsew")

btn42=Button(s,text="2",command="",padx=2, pady=2)
btn42.grid(row=3,column=1,sticky="nsew")

btn43=Button(s,text="3",command="",padx=2, pady=2)
btn43.grid(row=3,column=2,sticky="nsew")
btn44=Button(s,text="+",command="",padx=2, pady=2)
btn44.grid(row=3,column=3,sticky="nsew")


#5
btn31=Button(s,text="*",padx=2, pady=2)
btn31.grid(row=4,column=0,sticky="nsew")

btn32=Button(s,text="0",command="",padx=2, pady=2)
btn32.grid(row=4,column=1,sticky="nsew")

btn33=Button(s,text=".",command="",padx=2, pady=2)
btn33.grid(row=4,column=2,sticky="nsew")
btn34=Button(s,text="=",command="",padx=2, pady=2)
btn34.grid(row=4,column=3,sticky="nsew")


s.mainloop()


