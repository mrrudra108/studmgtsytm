import tkinter as  tk
from tkinter import ttk
from tkinter import messagebox
from tkcalendar import DateEntry
import pymysql
import tempfile
import os



win = tk.Tk()
win.geometry("1350x700+0+0")
win.title("Student Management System")  

title_label = tk.Label(win, text="Student Management System", font=("Arial", 24), fg="blue")
title_label.pack(side=tk.TOP,fill=tk.X )

# Create a frame for the buttons
detail_frame = tk.LabelFrame(win, text="Student Details", font=("Arial", 12, "bold"), padx=10, pady=10)
detail_frame.place(x=20, y=70, width=450, height=600)

data_frame = tk.LabelFrame(win, text="Student Data", font=("Arial", 12, "bold"), padx=10, pady=10)
data_frame.place(x=500, y=70, width=800, height=600)

#============= Variable ==================

roll_no = tk.StringVar()
name_var = tk.StringVar()
gender_var = tk.StringVar()
Branch_var = tk.StringVar()
Semester_var = tk.StringVar()
email_var = tk.StringVar()
contact_var = tk.StringVar()
dob_var = tk.StringVar()
address_var = tk.StringVar()

search_by = tk.StringVar()
search_txt = tk.StringVar()


#========== ENTERY ================

roll_no_label = tk.Label(detail_frame, text="Roll No:", font=("Arial", 12))
roll_no_label.grid(row=0, column=0, padx=10, pady=10)
roll_no_entry = tk.Entry(detail_frame, font=("Arial", 12), textvariable=roll_no)
roll_no_entry.grid(row=0, column=1, padx=10, pady=10)

name_label = tk.Label(detail_frame, text="Name:", font=("Arial", 12))
name_label.grid(row=1, column=0, padx=10, pady=10)
name_entry = tk.Entry(detail_frame, font=("Arial", 12), textvariable=name_var)
name_entry.grid(row=1, column=1, padx=10, pady=10)

gender_label = tk.Label(detail_frame, text="Gender:", font=("Arial", 12))
gender_label.grid(row=2, column=0, padx=10, pady=10)
gender_entry = ttk.Combobox(detail_frame, font=("Arial", 12), state="readonly",textvariable=gender_var)
gender_entry['values'] = ("male","Female","other")
gender_entry.grid(row=2, column=1, padx=10, pady=10)

Branch_label = tk.Label(detail_frame, text="Branch:", font=("Arial", 12))
Branch_label.grid(row=3, column=0, padx=10, pady=10)
Branch_entry = tk.Entry(detail_frame, font=("Arial", 12), textvariable=Branch_var)
Branch_entry.grid(row=3, column=1, padx=10, pady=10)

Semester_label = tk.Label(detail_frame, text="Semester:", font=("Arial", 12))
Semester_label.grid(row=4, column=0, padx=10, pady=10) 
Semester_entry = tk.Entry(detail_frame, font=("Arial", 12), textvariable=Semester_var)
Semester_entry.grid(row=4, column=1, padx=10, pady=10)

email_label = tk.Label(detail_frame, text="Email:", font=("Arial", 12))
email_label.grid(row=5, column=0, padx=10, pady=10)
email_entry = tk.Entry(detail_frame, font=("Arial", 12), textvariable=email_var)
email_entry.grid(row=5, column=1, padx=10, pady=10)

contact_label = tk.Label(detail_frame, text="Contact No:", font=("Arial", 12))
contact_label.grid(row=6, column=0, padx=10, pady=10)  
contact_entry = tk.Entry(detail_frame, font=("Arial", 12), textvariable=contact_var)
contact_entry.grid(row=6, column=1, padx=10, pady=10)

dob_label = tk.Label(detail_frame, text="D.O.B:", font=("Arial", 12))
dob_label.grid(row=7, column=0, padx=10, pady=10)
dob_entry = DateEntry(detail_frame, font=("Arial", 12), date_pattern='yyyy-mm-dd', textvariable=dob_var)
dob_entry.grid(row=7, column=1, padx=10, pady=10)

address_label = tk.Label(detail_frame, text="Address:", font=("Arial", 12))
address_label.grid(row=8, column=0, padx=10, pady=10)
address_entry = tk.Entry(detail_frame, font=("Arial", 12), textvariable=address_var)
address_entry.grid(row=8, column=1, padx=10, pady=10)

#======================= Function ========================================

def print_data():
    # Get all data from the table
    rows = Student_table.get_children()
    if not rows:
        messagebox.showinfo("Print", "No data to print.")
        return

    # Prepare data as text
    data_text = ""
    columns = Student_table["columns"]
    data_text += "\t".join(columns) + "\n"
    for row_id in rows:
        row = Student_table.item(row_id)['values']
        data_text += "\t".join(str(item) for item in row) + "\n"

    # Write to a temporary file and send to printer
    with tempfile.NamedTemporaryFile(delete=False, suffix=".txt", mode="w", encoding="utf-8") as f:
        f.write(data_text)
        temp_file = f.name

    # Windows print command
    os.startfile(temp_file, "print")

def fetch_data():
    conn = pymysql.connect(host="localhost", user="root", password="", database="sms1")
    curr = conn.cursor()
    curr.execute("select * from data")
    rows = curr.fetchall()
    if len(rows) != 0:
        Student_table.delete(*Student_table.get_children())
        for row in rows:
            Student_table.insert('', tk.END, values=row)
    conn.commit()
    conn.close()

def add_func():
    if roll_no.get() == "" or name_var.get() == "":
        messagebox.showerror("Error", "All fields are required") 
    else:
        conn = pymysql.connect(host="localhost", user="root", password="", database="sms1")
        curr = conn.cursor()
        curr.execute("insert into data values(%s,%s,%s,%s,%s,%s,%s,%s,%s)", (roll_no.get(), name_var.get(),gender_var.get(), Branch_var.get(), Semester_var.get(), email_var.get(), contact_var.get(), dob_var.get(), address_var.get()))
        conn.commit()
        fetch_data()
        conn.close()
        messagebox.showinfo("Success", "Record has been inserted")

def get_cursor():
    cursor_row = Student_table.focus()
    contents = Student_table.item(cursor_row)
    row = contents['values']
    roll_no.set(row[0])
    name_var.set(row[1])
    gender_var.set(row[2])
    Branch_var.set(row[3])
    Semester_var.set(row[4])
    email_var.set(row[5])
    contact_var.set(row[6])
    dob_var.set(row[7])
    address_var.set(row[8])

def update():
    conn = pymysql.connect(host="localhost", user="root", password="", database="sms1")
    curr = conn.cursor()
    curr.execute("update data set name=%s,gender=%s,Branch=%s,Semester=%s,email=%s,contact=%s,dob=%s,address=%s where roll_no=%s", (name_var.get(),gender_var.get(), Branch_var.get(), Semester_var.get(), email_var.get(), contact_var.get(), dob_var.get(), address_var.get(), roll_no.get()))
    conn.commit()
    fetch_data()
    conn.close()
    messagebox.showinfo("Success", "Record has been updated")

def delete():
    if roll_no.get() == "":
        messagebox.showerror("Error", "Please select a record to delete")
        return
    confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this record?")
    if confirm:
        conn = pymysql.connect(host="localhost", user="root", password="", database="sms1")
        curr = conn.cursor()
        curr.execute("delete from data where roll_no=%s", (roll_no.get(),))
        conn.commit()
        fetch_data()
        conn.close()
        clear()
        messagebox.showinfo("Deleted", "Record has been deleted")

def clear():
    roll_no.set("")
    name_var.set("")
    gender_var.set("")
    Branch_var.set("")
    Semester_var.set("")
    email_var.set("")
    contact_var.set("")
    dob_var.set("")
    address_var.set("") 

def search_data():
    if search_by.get() == "" or search_txt.get() == "":
        messagebox.showerror("Error", "Please select a search criteria and enter search text")
        return
    column_map = {
        "Roll No": "Roll No",
        "Name": "name",
        "Contact": "Contact No",
        "email": "email"
    }
    col = column_map.get(search_by.get())
    if not col:
        messagebox.showerror("Error", "Invalid search criteria")
        return
    conn = pymysql.connect(host="localhost", user="root", password="", database="sms1")
    curr = conn.cursor()
    query = f"SELECT * FROM data WHERE `{col}` LIKE %s"
    curr.execute(query, ('%' + search_txt.get() + '%',))
    rows = curr.fetchall()
    if len(rows) != 0:
        Student_table.delete(*Student_table.get_children())
        for row in rows:
            Student_table.insert('', tk.END, values=row)
    else:
        Student_table.delete(*Student_table.get_children())
        messagebox.showinfo("No Result", "No matching records found")
    conn.close()

def show_all():
    fetch_data()


#========================== BUTTON ======================================


btn_frame = tk.Frame(detail_frame, bg="lightgrey", bd=2, relief=tk.RIDGE)
btn_frame.place(x=10, y=500, width=420, height=50)

print_btn = tk.Button(btn_frame, text="Print", font=("Arial", 12), bg="blue", fg="white", width=6, command=print_data)
print_btn.grid(row=0, column=4, padx=10, pady=10)

add_btn = tk.Button(btn_frame, text="Add", font=("Arial", 12), bg="blue", fg="white", width=6,command=add_func)
add_btn.grid(row=0, column=0, padx=10, pady=10)

update_btn = tk.Button(btn_frame, text="Update", font=("Arial", 12), bg="blue", fg="white", width=6, command=update)
update_btn.grid(row=0, column=1, padx=10, pady=10)

delete_btn = tk.Button(btn_frame, text="Delete", font=("Arial", 12), bg="blue", fg="white", width=6, command=delete)
delete_btn.grid(row=0, column=2, padx=10, pady=10)

clear_btn = tk.Button(btn_frame, text="Clear", font=("Arial", 12), bg="blue", fg="white", width=6, command=clear)
clear_btn.grid(row=0, column=3, padx=10, pady=10)


#========================== SEARCH ======================================

search_frame = tk.Frame(data_frame, bg="lightgrey", bd=2, relief=tk.RIDGE)
search_frame.place(x=10, y=10, width=756, height=50)

search_by_label = tk.Label(search_frame, text="Search By:", font=("Arial", 12), bg="lightgrey")
search_by_label.grid(row=0, column=0, padx=10, pady=10)
search_by_entry = ttk.Combobox(search_frame, font=("Arial", 12), state="readonly", width=20, textvariable=search_by)
search_by_entry['values'] = ("Roll No","Name","Contact","email")
search_by_entry.grid(row=0, column=1, padx=10, pady=10)

search_txt_entry = tk.Entry(search_frame, font=("Arial", 12), textvariable=search_txt, width=15)
search_txt_entry.grid(row=0, column=4, padx=10, pady=10)

Search_btn = tk.Button(search_frame, text="Search", font=("Arial", 12), bg="blue", fg="white", width=8, command=search_data)
Search_btn.grid(row=0, column=2, padx=10, pady=10)

showall_btn = tk.Button(search_frame, text="Show All", font=("Arial", 12), bg="blue", fg="white", width=8, command=show_all)
showall_btn.grid(row=0, column=3, padx=10, pady=10)

#========================================= DataBase Frame ==================================

main_frame = tk.Frame(data_frame, bg="lightgrey", bd=2, relief=tk.RIDGE)
main_frame.pack(fill=tk.BOTH, expand=1, padx=10, pady=90 )

y_scroll = tk.Scrollbar(main_frame, orient=tk.VERTICAL)
x_scroll = tk.Scrollbar(main_frame, orient=tk.HORIZONTAL)

# Roll No, Name, gender, Branch, Semester, email, Contact No, D.O.B, Address
Student_table = ttk.Treeview(data_frame, columns=("Roll No","name","gender","Branch","Semester","email","Contact No","D.O.B","Address"), yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)
y_scroll.config(command=Student_table.yview)
x_scroll.config(command=Student_table.xview)

Student_table['show'] = 'headings'
Student_table.heading("Roll No", text="Roll No")
Student_table.heading("name", text="Name")  
Student_table.heading("gender", text="gender")
Student_table.heading("Branch", text="Branch")
Student_table.heading("Semester", text="Semester")  
Student_table.heading("email", text="email")
Student_table.heading("Contact No", text="Contact No")
Student_table.heading("D.O.B", text="D.O.B")
Student_table.heading("Address", text="Address")

Student_table.column("Roll No", width=100)
Student_table.column("name", width=100)
Student_table.column("gender", width=100   )
Student_table.column("Branch", width=100)
Student_table.column("Semester", width=100)
Student_table.column("email", width=150)
Student_table.column("Contact No", width=100)
Student_table.column("D.O.B", width=100)
Student_table.column("Address", width=200)


y_scroll.pack(side=tk.RIGHT, fill=tk.Y)
x_scroll.pack(side=tk.BOTTOM, fill=tk.X)

Student_table.pack(fill=tk.BOTH, expand=1)
fetch_data()

Student_table.bind("<ButtonRelease-1>", lambda event: get_cursor())

#========================================================================

win.mainloop()