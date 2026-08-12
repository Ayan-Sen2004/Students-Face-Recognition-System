import numpy as np
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk, ImageSequence
from tkinter import messagebox
import cv2
import os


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
class Train:
    def __init__(self, root):
        self.root=root
        self.root.geometry("1552x790+0+0")
        self.root.title("Face Recognition System-- Train Data")

        # Heading Label
        title_lbl=Label(self.root,text="TRAIN DATA SET",font=("times new roman",35,"bold"),bg="#F4E1A8", fg="green")
        title_lbl.place(x=0,y=0,width=1552,height=45)


        # Animated GIF Top 
        self.canvas = Canvas(self.root, width=1532, height=325)
        self.canvas.place(x=0, y=46, width=1535, height=300)

        # Load animated GIF
        self.gif = Image.open(r"D:\Student Face Recog system\Images\Top Image of Train data set.gif")
        self.frames = [ImageTk.PhotoImage(img.resize((1535, 300))) for img in ImageSequence.Iterator(self.gif)]
        self.frame_index = 0

        # Add first frame
        self.bg_image = self.canvas.create_image(0, 0, anchor="nw", image=self.frames[0])

        # Function to animate GIF
        self.animate_gif()

        # GIF End 
        

        # Bottam image
        img_bottam=Image.open(r"D:\Student Face Recog system\Images\Bottam image Data train.jpg")
        img_bottam=img_bottam.resize((1535, 450),Image.Resampling.LANCZOS)
        self.photoimg_bottam=ImageTk.PhotoImage(img_bottam)

        f_lbl=Label(self.root,image=self.photoimg_bottam)
        f_lbl.place(x=0,y=343, width=1535, height=450)

        # Button
        b1_1 = Button(f_lbl, text="TRAIN DATA",command=self.train_classifire ,cursor="hand2",font=("times new roman", 15, "bold"),bg="#E21EE9", fg="white")
        b1_1.place(relx=0.5, rely=0.8, anchor="center", width=220, height=40)


    # Train classifier
    def train_classifire(self):
        data_dir = r"D:\Student Face Recog system\data"
        
        if not os.path.exists(data_dir):
            messagebox.showerror("Error", f"Data directory not found: {data_dir}")
            return
            
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

        if len(path) == 0:
            messagebox.showerror("Error", "No images found in the data folder!\nPlease capture photo samples first.")
            return

        # Tkinter progress window (replaces cv2.imshow)
        prog_win = Toplevel(self.root)
        prog_win.title("Training in Progress...")
        prog_win.resizable(False, False)
        prog_win.grab_set()   # modal

        Label(prog_win, text="Training Face Recognition Model",
              font=("times new roman", 14, "bold"),
              bg="#001f3f", fg="cyan").pack(fill=X)

        preview_lbl = Label(prog_win, bg="black", width=200, height=200)
        preview_lbl.pack(padx=20, pady=10)

        status_lbl = Label(prog_win,
                           text="Starting...",
                           font=("times new roman", 11),
                           bg="white")
        status_lbl.pack(fill=X, padx=10)

        progress_bar = ttk.Progressbar(prog_win, length=400,
                                       mode="determinate",
                                       maximum=len(path))
        progress_bar.pack(padx=20, pady=10)

        prog_win.update()

        # Process images
        faces = []
        ids = []
        reg_to_id = {}
        next_id = 0
        processed = 0

        for image_path in path:
            try:
                img = Image.open(image_path).convert('L')
                imageNp = np.array(img, 'uint8')
                
                filename = os.path.split(image_path)[1]
                parts = filename.split('.')
                
                if len(parts) >= 3:
                    reg_number = parts[1]
                    
                    if reg_number not in reg_to_id:
                        reg_to_id[reg_number] = next_id
                        next_id += 1
                    
                    numeric_id = reg_to_id[reg_number]
                    faces.append(imageNp)
                    ids.append(numeric_id)

                    pil_preview = Image.fromarray(imageNp).resize((200, 200))
                    tk_preview = ImageTk.PhotoImage(pil_preview)
                    preview_lbl.config(image=tk_preview)
                    preview_lbl.image = tk_preview

                else:
                    print(f"Skipping invalid filename format: {filename}")
                    
            except Exception as e:
                print(f"Error processing {image_path}: {str(e)}")
                continue

            processed += 1
            progress_bar["value"] = processed
            status_lbl.config(
                text=f"Processing image {processed}/{len(path)} — {filename}"
            )
            prog_win.update()

        if len(faces) == 0:
            prog_win.destroy()
            messagebox.showerror("Error", "No valid training images found!\nMake sure images are in the 'data' folder.")
            return

        ids = np.array(ids)

        status_lbl.config(text="Building model — please wait...")
        prog_win.update()

        clf = create_lbph_recognizer()
        if clf is None:
            prog_win.destroy()
            messagebox.showerror(
                "OpenCV Error",
                "LBPH face recognizer is not available in your OpenCV installation.\n\n"
                "Install/repair opencv-contrib-python to enable training.",
            )
            return

        clf.train(faces, ids)
        clf.write("classifier.xml")
        
        import pickle
        with open("reg_to_id.pkl", "wb") as f:
            pickle.dump(reg_to_id, f)

        prog_win.destroy()
        messagebox.showinfo(
            "Result",
            f"Training dataset completed!\nTrained on {len(faces)} images from {len(reg_to_id)} students."
        )

    def animate_gif(self):
        self.frame_index = (self.frame_index + 1) % len(self.frames)
        self.canvas.itemconfig(self.bg_image, image=self.frames[self.frame_index])
        self.root.after(50, self.animate_gif)

if __name__=="__main__":
    root=Tk()
    obj=Train(root)
    root.mainloop()