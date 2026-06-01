import tkinter as tk

def auth():
    username = use_entry.get()
    password  = pass_entry.get()

    if username == 'mehedi' and password == 'open'  or username == 'Admin' and password == 'admin':
        result_label.configure(text='Access Granted')

    else:
        result_label.configure(text='Access Denied')



app = tk.Tk()
app.title('Authentication System')
use_label = tk.Label(app,text='Enter the username', padx=5,pady=5)
use_label.grid(row=0,column=0)
use_entry=tk.Entry(app,width = 20)
use_entry.grid(row=0,column=1)
pass_label = tk.Label(app,text="Enter the password",padx=5,pady=5)
pass_label.grid(row=1,column=0)
pass_entry= tk.Entry(app,width=20)
pass_entry.grid(row=1,column=1)

result_label= tk.Label(app,text= 'Forgot Password',padx=5,pady=5 )
result_label.grid(row=2,column=1)
bt= tk.Button(app,text = 'Submit',command=auth,width=15)
bt.grid(row=3,column=1)



app.mainloop()
