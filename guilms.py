import tkinter as tk
user=[]
root=tk.Tk()
root.title('LMS')
container=tk.Frame(root)
container.pack(expand=True,fill='both')
container.grid_rowconfigure(0,weight=1)
container.grid_columnconfigure(0,weight=1)
screen2=tk.Frame(container)
screen1=tk.Frame(container)
screen2.grid(row=0,column=0,sticky='nsew')
screen1.grid(row=0,column=0,sticky='nsew')
def registration():
    val=E1.get()
    if val.strip():  # Ensure input is not empty
        user.append(val)
        L3.config(text=f"Welcome {val}!")  # Update label with user's name
        E1.delete(0, tk.END)  # Clear the entry
        screen2.tkraise()  # Raise screen2
    else:
        L1.config(text="Name (cannot be empty)", fg="red") 
L1=tk.Label(screen1, text='Name')
L1.grid(row=0,column=0,padx=5,pady=5)
E1=tk.Entry(screen1)
E1.grid(row=0,column=1,padx=5,pady=5)
b1=tk.Button(screen1,text='AddUser',command=registration)
b1.grid(row=2,column=0)
L2=tk.Label(screen2, text='This is screen 2')
L2.pack()
L3=tk.Label(screen2, text='welcome')
L3.pack()
root.mainloop()