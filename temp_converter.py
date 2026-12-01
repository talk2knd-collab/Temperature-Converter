from tkinter import *

window=Tk()
window.geometry("500x250")
window.title("Temperature Converter")
window.config(background="white")

def convert():
    t=temp.get()
    if t.isdigit():
        error_message.grid_forget()
        f=(float(t)*9/5)+32
        output.config(text="Temperature in Farenheit: "+str(f))
    else:
        error_message.grid(row=1,column=1)



temp=Label(window,text="Celsius -> Farenheit",bg="white",fg="grey",font=("Arial",25))
temp.pack()

frame=Frame(window)
frame.pack(pady=20)

subtitle=Label(frame,text="Enter Temperature In Celsius:",bg="white",fg="black",font=("Arial",12))
subtitle.grid(row=0,column=0)

temp=Entry(frame,width=15,bg="white",fg="Black",font=("Arial",12))
temp.grid(row=0,column=1)

convert=Button(frame,text="Convert",bg="lime",fg="Black",font=("Arial",15),command=convert)
convert.grid(row=5,columnspan=2,pady=10)

output=Label(frame,bg="White",fg="Black",font=("Arial",12))
output.grid(row=3,column=0,columnspan=2,pady=10)

error_message=Label(frame,text="Please enter a valid input.",bg="white",fg="red",font=("Arial",8))



window.mainloop()