import numpy as np
from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk, ImageSequence
import mysql.connector
import cv2
import os
import pickle
from datetime import datetime


def create_lbph_recognizer():
    """Create an LBPH recognizer across OpenCV API variants."""
    face_module = getattr(cv2, "face", None)
    if face_module is None:
        return None

    if hasattr(face_module, "LBPHFaceRecognizer_create"):
        return face_module.LBPHFaceRecognizer_create()

    lbph_cls = getattr(face_module, "LBPHFaceRecognizer", None)
    if lbph_cls and hasattr(lbph_cls, "create"):
        return lbph_cls.create()

    return None

# Making class
class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1552x790+0+0")
        self.root.title("Face Recognition System-- Face Detector")

        # Load the ID to registration number mapping
        self.id_to_reg = {}
        if os.path.exists("reg_to_id.pkl"):
            with open("reg_to_id.pkl", "rb") as f:
                reg_to_id = pickle.load(f)
                # Reverse the mapping: ID -> Registration Number
                self.id_to_reg = {v: k for k, v in reg_to_id.items()}

        # Heading (must be inside __init__)
        title_lbl = Label(self.root, text="FACE RECOGNITION",font=("times new roman", 35, "bold"),bg="#2FEF5C", fg="#4242E4")
        title_lbl.place(x=0, y=0, width=1552, height=45)

        # Left image
        img_left=Image.open(r"D:\Student Face Recog system\Images\Bottam image Data train.jpg")
        img_left=img_left.resize((750, 800),Image.Resampling.LANCZOS)
        self.photoimg_left=ImageTk.PhotoImage(img_left)

        f_lbl=Label(self.root,image=self.photoimg_left)
        f_lbl.place(x=0,y=47, width=750, height=800)

        # Right Image 
        img_right=Image.open(r"D:\Student Face Recog system\Images\Right image.jpg")
        img_right=img_right.resize((800, 800),Image.Resampling.LANCZOS)
        self.photoimg_right=ImageTk.PhotoImage(img_right)

        f_lbl1=Label(self.root,image=self.photoimg_right)
        f_lbl1.place(x=752,y=47, width=800, height=800)

        # Button 
        face_recog_btn = Button(f_lbl1, text="Face Recognition", cursor="hand2",command=self.face_recog,font=("times new roman", 15, "bold"), bg="#0EDF1F", fg="white")
        face_recog_btn.place(relx=0.5, rely=0.711, anchor='center', width=220, height=40)

    def mark_attendance(self, roll, name, reg, dep):
        """Mark attendance in a CSV file"""
        now = datetime.now()
        date_str = now.strftime("%Y-%m-%d")
        time_str = now.strftime("%H:%M:%S")
        
        # Create attendance folder if it doesn't exist
        if not os.path.exists("Attendance"):
            os.makedirs("Attendance")
        
        filename = f"Attendance/Attendance_{date_str}.csv"
        
        # Check if already marked today
        marked = False
        if os.path.exists(filename):
            with open(filename, "r") as f:
                lines = f.readlines()
                for line in lines:
                    if reg in line:
                        marked = True
                        break
        
        # Write attendance if not marked
        if not marked:
            with open(filename, "a") as f:
                if not os.path.exists(filename) or os.path.getsize(filename) == 0:
                    f.write("Registration,Roll,Name,Depertment,Date,Time\n")
                f.write(f"{reg},{roll},{name},{dep},{date_str},{time_str}\n")
            print(f"Attendance marked for {name} ({reg})")
            return True
        else:
            print(f"Attendance already marked for {name} ({reg})")
            return False

    # Face Recognition
    def face_recog(self):
        # Check if classifier exists
        if not os.path.exists("classifier.xml"):
            messagebox.showerror("Error", "Classifier not found!\n\nPlease train the data first by clicking 'Train Data' button.", parent=self.root)
            return
        
        # Check if mapping exists
        if not os.path.exists("reg_to_id.pkl"):
            messagebox.showerror("Error", "ID mapping not found!\n\nPlease train the data first by clicking 'Train Data' button.", parent=self.root)
            return

        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)

            coord = []

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)

                id, predict = clf.predict(gray_image[y:y + h, x:x + w])
                confidence = int(100 * (1 - predict / 300))

                # Get registration number from ID
                reg_number = self.id_to_reg.get(id, "Unknown")
                
                if reg_number == "Unknown":
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                    cv2.putText(img, "Unknown Face", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 2)
                    coord = [x, y, w, h]
                    continue

                try:
                    # DB Connection with buffered cursor
                    conn = mysql.connector.connect(
                        host="localhost",
                        username="root",
                        password="Ayan@123",
                        database="face_recognizer"
                    )
                    my_cursor = conn.cursor(buffered=True)

                    # Fetch details from DB using registration number
                    my_cursor.execute("SELECT name, roll, dep, reg FROM students WHERE reg=%s", (reg_number,))
                    result = my_cursor.fetchone()
                    
                    conn.close()

                    # Show details if confidence good
                    if result and confidence > 77:
                        name = result[0]
                        roll = result[1]
                        dep = result[2]
                        reg = result[3]
                        
                        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
                        cv2.putText(img, f"Roll: {roll}", (x, y - 65), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 255, 0), 2)
                        cv2.putText(img, f"Name: {name}", (x, y - 40), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 255, 0), 2)
                        cv2.putText(img, f"Dept: {dep}", (x, y - 15), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 255, 0), 2)
                        
                        # Mark attendance
                        self.mark_attendance(roll, name, reg, dep)
                    else:
                        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                        cv2.putText(img, "Low Confidence", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 2)

                except Exception as e:
                    print(f"Database error: {str(e)}")
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                    cv2.putText(img, "DB Error", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 2)

                coord = [x, y, w, h]

            return coord

        def recognize(img, clf, faceCascade):
            coord = draw_boundary(img, faceCascade, 1.1, 10, (255, 25, 255), "Face", clf)
            return img

        # Load cascade and recognizer
        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        
        if faceCascade.empty():
            messagebox.showerror("Error", "haarcascade_frontalface_default.xml not found!", parent=self.root)
            return
            
        clf = create_lbph_recognizer()
        if clf is None:
            messagebox.showerror(
                "OpenCV Error",
                "LBPH face recognizer is not available in your OpenCV installation.\n\n"
                "Install/repair opencv-contrib-python, then train data again.",
                parent=self.root
            )
            return

        clf.read("classifier.xml")  
        print("\n" + "="*50)
        print("Face Recognition Started!")
        print("Press 'Q' to quit")
        print("="*50 + "\n")

        # Start video capture
        video_cap = cv2.VideoCapture(0)
        
        if not video_cap.isOpened():
            messagebox.showerror("Error", "Cannot open camera!", parent=self.root)
            return

        try:
            while True:
                ret, img = video_cap.read()
                if not ret:
                    print("Failed to grab frame")
                    break
                
                img = recognize(img, clf, faceCascade)
                cv2.imshow("Welcome to Face Recognition - Press Q to Quit", img)

                # Press 'q' to exit
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
                    
                # Check if window is closed
                if cv2.getWindowProperty("Welcome to Face Recognition - Press Q to Quit", cv2.WND_PROP_VISIBLE) < 1:
                    break

        except Exception as e:
            print(f"Error: {str(e)}")
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}", parent=self.root)
        
        finally:
            video_cap.release()
            cv2.destroyAllWindows()
            print("Face Recognition Stopped")
            


if __name__=="__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()