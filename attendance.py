from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox, filedialog
import csv
import os
from datetime import datetime


# Making class
class Attendance:
    def __init__(self, root):
        self.root=root
        self.root.geometry("1552x790+0+0")
        self.root.title("Face Recognition System-- Attendance Window")

        # Variables
        self.var_reg=StringVar()
        self.var_name=StringVar()
        self.var_dep=StringVar()
        self.var_date=StringVar()
        self.var_time=StringVar()

        # Heading 
        title_lbl=Label(self.root,text="ATTENDANCE WINDOW",font=("times new roman",35,"bold"),bg="#9216F0", fg="#FBFBFF")
        title_lbl.place(x=0,y=0,width=1552,height=45)

        # 1st Image 
        img=Image.open(r"D:\Student Face Recog system\Images\attendance left window.webp")
        img=img.resize((776, 130),Image.Resampling.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=48, width=776, height=130)

        # 2nd Image
        img2=Image.open(r"D:\Student Face Recog system\Images\Students_button.jpeg")
        img2=img2.resize((776, 130),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)    

        f_lbl=Label(self.root,image=self.photoimg2)
        f_lbl.place(x=776,y=48, width=776, height=130)

        # Student Window background
        img4 = Image.open(r"D:\Student Face Recog system\Images\Student window bg.jpg")
        img4=img4.resize((1552, 650),Image.Resampling.LANCZOS)
        self.photoimg4=ImageTk.PhotoImage(img4)

        bg_img4=Label(self.root, image=self.photoimg4)
        bg_img4.place(x=0,y=175, width=1552, height=650)

        # Secondary white background/frame
        main_frame=Frame(bg_img4,bd=2)
        main_frame.place(x=5,y=5,width=1523,height=600)

        # Left label frame
        Left_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Attendance Details",font=("times new roman",14,"bold"))
        Left_frame.place(x=10,y=10,width=730,height=580)

        img_left=Image.open(r"D:\Student Face Recog system\Images\Student left frame.webp")
        img_left=img_left.resize((720,130),Image.Resampling.LANCZOS)
        self.photoimg_left=ImageTk.PhotoImage(img_left)

        f_lbl=Label(Left_frame,image=self.photoimg_left)
        f_lbl.place(x=3,y=0,width=720,height=130)

        # Left Frame Inside 
        left_inside_frame=Frame(Left_frame,bd=2,relief=RIDGE,bg="white")
        left_inside_frame.place(x=7,y=135,width=710,height=430) 

        # Labels and entry
        # Registration Number
        Attendance_ID=Label(left_inside_frame,text="Reg. No:",font=("times new roman",13,"bold"),bg="white")
        Attendance_ID.grid(row=0,column=0,padx=10,pady=10,sticky=W)

        studentID_entry=ttk.Entry(left_inside_frame,textvariable=self.var_reg,width=20,font=("times new roman",13))
        studentID_entry.grid(row=0,column=1,padx=10,pady=10,sticky=W)

        # Student name
        studentName_label=Label(left_inside_frame,text="Name:",font=("times new roman",13,"bold"),bg="white")
        studentName_label.grid(row=0,column=2,padx=10,pady=10,sticky=W)

        studentName_entry=ttk.Entry(left_inside_frame,textvariable=self.var_name,width=20,font=("times new roman",13))
        studentName_entry.grid(row=0,column=3,padx=10,pady=10,sticky=W)

        # Student Department
        studentDept_label=Label(left_inside_frame,text="Department:",font=("times new roman",13,"bold"),bg="white")
        studentDept_label.grid(row=1,column=0,padx=10,pady=10,sticky=W)

        studentDept_entry=ttk.Entry(left_inside_frame,textvariable=self.var_dep,width=20,font=("times new roman",13))
        studentDept_entry.grid(row=1,column=1,padx=10,pady=10,sticky=W)

        # Date 
        Date_label=Label(left_inside_frame,text="Date:",font=("times new roman",13,"bold"),bg="white")
        Date_label.grid(row=1,column=2,padx=10,pady=10,sticky=W)

        Date_entry=ttk.Entry(left_inside_frame,textvariable=self.var_date,width=20,font=("times new roman",13))
        Date_entry.grid(row=1,column=3,padx=10,pady=10,sticky=W)

        # Roll Number
        Roll_label=Label(left_inside_frame,text="Roll No:",font=("times new roman",13,"bold"),bg="white")
        Roll_label.grid(row=2,column=0,padx=10,pady=10,sticky=W)

        self.var_roll=StringVar()
        Roll_entry=ttk.Entry(left_inside_frame,textvariable=self.var_roll,width=20,font=("times new roman",13))
        Roll_entry.grid(row=2,column=1,padx=10,pady=10,sticky=W)

        # Time
        Time_label=Label(left_inside_frame,text="Time:",font=("times new roman",13,"bold"),bg="white")
        Time_label.grid(row=2,column=2,padx=10,pady=10,sticky=W)

        Time_entry=ttk.Entry(left_inside_frame,textvariable=self.var_time,width=20,font=("times new roman",13))
        Time_entry.grid(row=2,column=3,padx=10,pady=10,sticky=W)

        # Buttons Frame
        btn_frame=Frame(left_inside_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=160, width=705,height=50)

        import_btn=Button(btn_frame,text="Import csv",command=self.import_csv,width=16,font=("times new roman",12,"bold"),bg="blue",fg="white")
        import_btn.grid(row=0,column=0,padx=2,pady=5,sticky=W)

        export_btn=Button(btn_frame,text="Export csv",command=self.export_csv,width=16,font=("times new roman",12,"bold"),bg="green",fg="white")
        export_btn.grid(row=0,column=1,padx=2,pady=5)

        update_btn=Button(btn_frame,text="Update",command=self.update_data,width=16,font=("times new roman",12,"bold"),bg="orange",fg="white")
        update_btn.grid(row=0,column=2,padx=2,pady=5)

        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=16,font=("times new roman",12,"bold"),bg="red",fg="white")
        reset_btn.grid(row=0,column=3,padx=2,pady=5,sticky=E)

        # Right label Frame
        Right_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Attendance Details",font=("times new roman",14,"bold"))
        Right_frame.place(x=750,y=10,width=760,height=580)

        # Table Frame
        table_frame=Frame(Right_frame,bd=2,relief=RIDGE,bg="white")
        table_frame.place(x=5,y=5,width=745,height=550)

        # Scroll bar table
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.AttendanceReportTable=ttk.Treeview(table_frame,columns=("reg","roll","name","dep","date","time"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)

        self.AttendanceReportTable.heading("reg",text="Registration No.")
        self.AttendanceReportTable.heading("roll",text="Roll No.")
        self.AttendanceReportTable.heading("name",text="Name")
        self.AttendanceReportTable.heading("dep",text="Department")
        self.AttendanceReportTable.heading("date",text="Date")
        self.AttendanceReportTable.heading("time",text="Time")

        self.AttendanceReportTable["show"]="headings"
        
        self.AttendanceReportTable.column("reg",width=140)
        self.AttendanceReportTable.column("roll",width=100)
        self.AttendanceReportTable.column("name",width=130)
        self.AttendanceReportTable.column("dep",width=100)
        self.AttendanceReportTable.column("date",width=110)
        self.AttendanceReportTable.column("time",width=100)

        self.AttendanceReportTable.pack(fill=BOTH,expand=1)
        self.AttendanceReportTable.bind("<ButtonRelease>",self.get_cursor)

    # Get cursor
    def get_cursor(self,event=""):
        cursor_row=self.AttendanceReportTable.focus()
        content=self.AttendanceReportTable.item(cursor_row)
        data=content["values"]

        if data:
            self.var_reg.set(data[0])
            self.var_roll.set(data[1])
            self.var_name.set(data[2])
            self.var_dep.set(data[3])
            self.var_date.set(data[4])
            self.var_time.set(data[5])

    # Update function
    def update_data(self):
        if self.var_reg.get()=="" or self.var_name.get()=="":
            messagebox.showerror("Error","Registration Number and Name are required!",parent=self.root)
            return
        
        try:
            # Get selected item
            selected_item = self.AttendanceReportTable.focus()
            if not selected_item:
                messagebox.showerror("Error","Please select a record to update!",parent=self.root)
                return
            
            # Update the selected row
            self.AttendanceReportTable.item(selected_item, values=(
                self.var_reg.get(),
                self.var_roll.get(),
                self.var_name.get(),
                self.var_dep.get(),
                self.var_date.get(),
                self.var_time.get()
            ))
            
            messagebox.showinfo("Success","Attendance record updated successfully!",parent=self.root)
            self.reset_data()
            
        except Exception as e:
            messagebox.showerror("Error",f"Error updating record: {str(e)}",parent=self.root)

    # Reset function
    def reset_data(self):
        self.var_reg.set("")
        self.var_roll.set("")
        self.var_name.set("")
        self.var_dep.set("")
        self.var_date.set("")
        self.var_time.set("")

    # Import CSV
    def import_csv(self):
        global mydata
        mydata=[]
        
        filename=filedialog.askopenfilename(
            initialdir=os.getcwd(),
            title="Select CSV File",
            filetypes=(("CSV Files","*.csv"),("All Files","*.*"))
        )
        
        if filename:
            try:
                with open(filename,newline='') as csvfile:
                    csvreader=csv.reader(csvfile)
                    next(csvreader)  # Skip header
                    for row in csvreader:
                        mydata.append(row)
                
                # Clear existing data
                self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
                
                # Insert new data
                for i in mydata:
                    self.AttendanceReportTable.insert("",END,values=i)
                
                messagebox.showinfo("Success","CSV file imported successfully!",parent=self.root)
            except Exception as e:
                messagebox.showerror("Error",f"Error importing CSV: {str(e)}",parent=self.root)

    # Export CSV
    def export_csv(self):
        try:
            if len(self.AttendanceReportTable.get_children())==0:
                messagebox.showerror("Error","No data to export!",parent=self.root)
                return
            
            filename=filedialog.asksaveasfilename(
                initialdir=os.getcwd(),
                title="Save CSV File",
                defaultextension=".csv",
                filetypes=(("CSV Files","*.csv"),("All Files","*.*"))
            )
            
            if filename:
                with open(filename,'w',newline='') as csvfile:
                    csvwriter=csv.writer(csvfile)
                    csvwriter.writerow(["Registration","Roll","Name","Department","Date","Time"])
                    
                    for row in self.AttendanceReportTable.get_children():
                        csvwriter.writerow(self.AttendanceReportTable.item(row)["values"])
                
                messagebox.showinfo("Success","Data exported successfully!",parent=self.root)
        except Exception as e:
            messagebox.showerror("Error",f"Error exporting CSV: {str(e)}",parent=self.root)


# Run 
if __name__=="__main__":
    root=Tk()
    obj=Attendance(root)
    root.mainloop()