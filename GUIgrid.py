import tkinter as tk
def displayuser():
    print('hello world')
root=tk.Tk()
root.title='Library Management System'
L1=tk.Label(root,text='Name')
L1.grid(row=0,column=0,padx=10,pady=10)
Nameentry=tk.Entry(root)
Nameentry.grid(row=0,column=1,padx=10,pady=10)
L2=tk.Label(root,text='ID')
L2.grid(row=1,column=0,padx=10,pady=10)
IDentry=tk.Entry(root)
IDentry.grid(row=1,column=1,padx=10,pady=10)
B1=tk.Button(root,text='AddUser',command=displayuser)
B1.grid(row=2,column=0)
root.mainloop()