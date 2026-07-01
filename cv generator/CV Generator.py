from tkinter import  *
import pyqrcode
from fpdf import FPDF
from tkinter import messagebox

class PDFCV(FPDF):
    def header(self):
       self.image("MY_website.png",10,8,33,title="Portfolio site")


    def footer(self):
        pass

    def generate_cv(self,name,email,education,address,phone,work_experience,about_me):
        self.add_page()
        self.ln(20)

        self.set_font("arial","B",25)
        self.cell(0,10,name,new_x="LMARGIN",new_y="NEXT",align="c")

        self.set_font("arial", "B", 20)
        self.cell(0, 10, "contact", new_x="LMARGIN", new_y="NEXT", align="L")

        self.set_font("Arial", "", 10)

        # self.cell(0, 5, "Name: {}".format(name), new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 5, "Email: {}".format(email),
                  new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 5, "Phone: {}".format(phone),
                  new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 5, "Address: {}".format(address),
                  new_x="LMARGIN", new_y="NEXT")

        self.output("cv.pdf")

def generate_cv() :
    name = entry_name.get()
    email = entry_email.get()
    address = entry_address.get()
    website = entry_website.get()
    phone = entry_phone.get()
    work_experience = []
    education = []


    work_experience_lines = entry_experience.get("1.0",END).strip().split("\n")
    for line in work_experience_lines:
        title,description = line.split(":")
        work_experience.append({"Job title":title.strip(),"description":description.strip()})

    education_line = entry_education.get("1.0",END).strip().split("\n")
    for line in education_line:
        degree,university = line.split(":")
        education.append({"degree":degree.strip(),"university":university.strip()})

    about_me = entry_about_me.get("1.0",END)

    qrcode = pyqrcode.create(website)
    qrcode.png("MY_website.png",scale=5)

    if not name or not email or not phone or not address or not education or not work_experience or not about_me :
        messagebox.showerror("Error!,please fill all the details")
        return

    cv = PDFCV()
    cv.generate_cv(name,email,education,address,phone,work_experience,about_me)


    # print(work_experience)
    # print(education)
    # print(about_me)


window = Tk()
window.title("CV Generator")
# window.geometry("500x500")

label_name = Label(window,text="Name: ")
label_name.pack()
entry_name = Entry(window)
entry_name.pack()

label_email = Label(window,text="Email: ")
label_email.pack()
entry_email = Entry(window)
entry_email.pack()

label_phone = Label(window,text="Phone: ")
label_phone.pack()
entry_phone = Entry(window)
entry_phone.pack()

label_address = Label(window,text="Address: ")
label_address.pack()
entry_address = Entry(window)
entry_address.pack()

label_website = Label(window,text="Website ")
label_website.pack()
entry_website = Entry(window)
entry_website.pack()

label_skill = Label(window,text="Skills(Enter one skill per line)")
label_skill.pack()
entry_skill = Text(window,height=5)
entry_skill.pack()

label_education = Label(window,text="Education(Format = Degree : University)")
label_education.pack()
entry_education = Text(window,height=5)
entry_education.pack()

label_experience = Label(window,text="Experience(Format = Job Title : Description)")
label_experience.pack()
entry_experience = Text(window,height=5)
entry_experience.pack()

label_about_me = Label(window,text="About Me")
label_about_me.pack()
entry_about_me = Text(window,height=5)
entry_about_me.pack()

button = Button(window,text="Generate CV",command=generate_cv)
button.pack()


window.mainloop()