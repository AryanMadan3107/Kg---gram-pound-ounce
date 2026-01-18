from tkinter import *

def kgconversion():
    kg=kgentry.get()
    try:
        kg=float(kg)
        g=kg*1000
        gramentry.delete(0,END)
        gramentry.insert(0,g)
    except ValueError:
        print("Wrong input")



root = Tk()
root.geometry("800x800")
root.config(background="#86bff8")
root.title("Kg-->gram,pound & ounce")

kglbl=Label(root,text="Enter kg:",font=("Arial",30),bg="#86bff8",fg="White")
kglbl.grid(row=0,column=0,pady=70,padx=20)

kgentry=Entry(root)
kgentry.grid(row=0,column=1,pady=70,padx=60)

kgbutton=Button(root,text="Enter kg:",font=("Arial",20),bg="White",fg="#86bff8",command=kgconversion)
kgbutton.grid(row=0,column=2)

gramlbl=Label(root,text="Gram",font=("Arial",20),bg="#86bff8",fg="White")
gramlbl.grid(row=1,column=0)

gramentry=Entry(root)
gramentry.grid(row=2,column=0)

poundlbl=Label(root,text="Pound",font=("Arial",20),bg="#86bff8",fg="White")
poundlbl.grid(row=3,column=1)

poundentry=Entry(root)

root.mainloop()