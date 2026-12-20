from tkinter import *
import random
from password import *
import pandas
from tkinter import messagebox
import json

############
password_output = []

def  rnd_picker(name,number):
    for a in random.sample(name,k=number):
        password_output.append(str(a))


def password_generator ():
    password_entry.delete(0,END)
    global password_output
    password_output = []
    rnd_picker(numbers,3)
    rnd_picker(alphabet,9)
    rnd_picker(symbols,4)
    random.shuffle(password_output)
    password_entry.insert(0,string=f"{''.join(password_output)}")
    password_entry.clipboard_clear()
    password_entry.clipboard_append(string=f"{''.join(password_output)}")
############
def add_data():
    if website_entry.get()=="" or email_entry.get()=="" or password_entry.get()=="" :
        messagebox.showerror(title="Error",message="please fill all the fields")
    else:
        entry_data_check = messagebox.askokcancel(message=f"Is the entered data correct?\n\nwebsite : {website_entry.get()}\nEmail/Username : {email_entry.get()}\nPassword : {password_entry.get()}")
        if entry_data_check:
            website = website_entry.get()           
            email = email_entry.get()
            password =  password_entry.get()
            entry_dic = {website : {
            "email" : email, 
            "password" : password
            }}
            try:
                with open("data.json","r") as data_file:
                    data_dic = json.load(data_file)
                    data_dic.update(entry_dic)
                    # org_dic.update(entry_dic)
                with open("data.json",mode="w") as data_file:
                    json.dump(data_dic,data_file,indent=4)
            except(json.JSONDecodeError,FileNotFoundError):
                    with open("data.json",mode="w") as data_file:
                        json.dump(entry_dic,data_file,indent=4)         

            website_entry.delete(0,END)
            password_entry.delete(0,END)
###########
def search() :
    try:
        with open("data.json","r") as data:
            data_dic = json.load(data) 
            website = website_entry.get()
            email_entry.delete(0,END)
            password_entry.delete(0,END)  
            email_entry.insert(0,string = data_dic[website]['email'])
            password_entry.insert(0,string = data_dic[website]['password'])

    except(FileNotFoundError,json.JSONDecodeError,KeyError):
        with open("data.json","w") as data:
            pass
        messagebox.showerror(title="Error",message="No data was found!")
        


    

###########

window = Tk()
window.title("Password Generator")
window.config(padx=30,pady=50)
############
logo = PhotoImage(file="logo.png")
canvas = Canvas(width=200,height=189)
canvas.create_image(110,85,image=logo)
canvas.grid(row=1,column=2)
############
website_text = Message(text="Website",width=100)
website_text.grid(row=2,column=1)

website_entry = Entry(width=33)
website_entry.grid(row=2,column=2)

search_button = Button(text="Search",width=14,command=search)
search_button.grid(row=2,column=3)
##############
email_text = Message(text="Email/Username:",width=100)
email_text.grid(row=3,column=1)

email_entry = Entry(width=52)
email_entry.grid(row=3,column=2,columnspan=2)
##############
password_text = Message(text="Password:",width=100)
password_text.grid(row=4,column=1)

password_entry = Entry(width=33)
password_entry.grid(row=4,column=2)

password_button = Button(text="Generate Password",command=password_generator)
password_button.grid(row=4,column=3)
###############
add_button = Button(text="Add",width=44,command=add_data)
add_button.grid(row=5,column=2,columnspan=2)
###############





window.mainloop()
