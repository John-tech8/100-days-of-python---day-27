import tkinter
from tkinter import Label, Entry


def miles_to_km():
    miles=float(miles_input.get())
    km=miles * 1.609
    kilometers_label.config(text=f"{km}")



window=tkinter.Tk()
window.title("Miles to Kilometer converter")
window.minsize(500,300)
window.config(padx=100,pady=100)





miles_label=Label(text="Miles")
miles_label.grid(row=0,column=2)

is_equal=Label(text="is equal to" )
is_equal.grid(row=1,column=0)

km_label=Label(text="km")
km_label.grid(row=1,column=2)




calculate_button= tkinter.Button(text="calculate",command=miles_to_km)
calculate_button.grid(row=2,column=1)



kilometers_label=Label(text="0")
kilometers_label.grid(row=1,column=1)



miles_input=Entry(width=10)
miles_input.grid(row=0,column=1)





window.mainloop()