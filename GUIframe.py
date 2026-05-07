import tkinter as tk
root=tk.Tk()
root.title='Library Management System'
Header=tk.Frame(root,height=50,bg='lightgreen')
Header.pack(fill='x')
Sidebar=tk.Frame(root,bg='red',width=100)
Sidebar.pack(fill='y',side='left')
mainsection=tk.Frame(root,bg='yellow')
mainsection.pack(fill='both',expand=True)
root.mainloop()