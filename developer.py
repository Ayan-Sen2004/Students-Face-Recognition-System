import os
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox, filedialog
import webbrowser

# Making class
class Developer:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1552x790+0+0")
        self.root.title("Face Recognition System -- Developer Info Window")

        # Heading 
        title_lbl = Label(self.root, text="DEVELOPER DETAILS", font=("times new roman", 35, "bold"), bg="#BAF530", fg="#BA15EC")
        title_lbl.place(x=0, y=0, width=1552, height=45)

        # Developer background image
        try:
            img4 = Image.open(r"D:\Student Face Recog system\Images\Developer background.jpg")
            img4 = img4.resize((1552, 750), Image.Resampling.LANCZOS)
            self.photoimg4 = ImageTk.PhotoImage(img4)
            bg_img4 = Label(self.root, image=self.photoimg4)
            bg_img4.place(x=0, y=50, width=1552, height=750)
        except:
            # If background image not found, use solid color
            bg_img4 = Label(self.root, bg="#1a1a2e")
            bg_img4.place(x=0, y=50, width=1552, height=750)

        # Developer data - NOW 8 DEVELOPERS
        developers = [
            {
                "name": "Ayan Sen",
                "role": "Lead Developer",
                "linkedin": "https://www.linkedin.com/in/ayan-sen-5507702a4",
                "github": "https://github.com/Hii-Ayan933",
                "photo_path": r"D:\Student Face Recog system\Images\Dev Ayan.jpg"
            },
            {
                "name": "Shibaji Dhibar",
                "role": "Backend Developer",
                "linkedin": "https://www.linkedin.com/in/shibaji-dhibar-593897398?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app",
                "github": "https://github.com/God-Of-Diablo",
                "photo_path": "D:\Student Face Recog system\Images\Shibaji ai.jpeg"
            },
            {
                "name": "Rupam Mondal",
                "role": "ML Engineer",
                "linkedin": "http://www.linkedin.com/in/rupam-mondal-a7b46a395",
                "github": "https://github.com/mailrupam25-collab",
                "photo_path": r"D:\Student Face Recog system\Images\Rupam pic.jpg"
            },
            {
                "name": "Madhumita Maity",
                "role": "Frontend Developer",
                "linkedin": "https://in.linkedin.com/in/madhumita-maity-b8b08038a",
                "github": "https://github.com/madhumita-maity",
                "photo_path": r"D:\Student Face Recog system\Images\Madhumita ai.jpg"
            },
            {
                "name": "Pranab Garai",
                "role": "UI/UX Designer",
                "linkedin": "https://www.linkedin.com/in/pranab-garai",
                "github": "https://github.com/pranab-garai",
                "photo_path": r"D:\Student Face Recog system\Images\Pranab ai.png"
            },
            {
                "name": "Koushik Saha",
                "role": "Database Admin",
                "linkedin": "https://www.linkedin.com/in/amit-kumar-db",
                "github": "https://github.com/koushik-saha-db",
                "photo_path": r"D:\Student Face Recog system\Images\Koushik ai.png"
            },
            {
                "name": "Surajeet Mahato",
                "role": "QA Engineer",
                "linkedin": "https://www.linkedin.com/in/sneha-roy-qa",
                "github": "https://github.com/sneha-roy-qa",
                "photo_path": None
            },
            {
                "name": "Subhayu Bhowmick",
                "role": "DevOps Engineer",
                "linkedin": "https://www.linkedin.com/in/subhayu-bhowmick-288243391",
                "github": "https://github.com/Subhayu11?tab=repositories",
                "photo_path": r"D:\Student Face Recog system\Images\Subhayu .jpg"
            }
        ]

        # Create developer cards directly on background
        # 4 cards per row layout (CHANGED FROM 3 TO 4)
        positions = [
            (50, 80), (410, 80), (770, 80), (1130, 80),      # Row 1 - 4 cards
            (50, 420), (410, 420), (770, 420), (1130, 420)   # Row 2 - 4 cards
        ]

        for idx, dev in enumerate(developers):
            if idx < len(positions):
                x, y = positions[idx]
                self.create_developer_card(self.root, dev, x, y)

    def create_developer_card(self, parent, dev_info, x, y):
        # Create a frame for the card (SMALLER WIDTH: 340 instead of 400)
        card_frame = Frame(parent, bd=3, relief=RIDGE, bg='#1a1a2e')
        card_frame.place(x=x, y=y, width=340, height=310)

        # Photo frame
        photo_frame = Frame(card_frame, bg='#1a1a2e')
        photo_frame.pack(pady=10)

        # Load and display photo (SMALLER: 130x130 instead of 150x150)
        try:
            if dev_info["photo_path"] and os.path.exists(dev_info["photo_path"]):
                img = Image.open(dev_info["photo_path"])
            else:
                # Create a dummy image with initials
                img = Image.new('RGB', (130, 130), color='#0f3460')
                
            img = img.resize((130, 130), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            
            photo_label = Label(photo_frame, image=photo, bg='#1a1a2e')
            photo_label.image = photo  # Keep a reference
            photo_label.config(bg='#1a1a2e')
            photo_label.pack()
        except:
            # Fallback: text-based photo placeholder
            placeholder = Label(photo_frame, text=dev_info["name"][0], 
                              font=("times new roman", 50, "bold"),
                              bg="#0f3460", fg="white", width=5, height=2)
            placeholder.pack()

        # Name (SMALLER FONT: 16 instead of 18)
        name_label = Label(card_frame, text=dev_info["name"], 
                          font=("times new roman", 16, "bold"),
                          fg="#BAF530", bg='#1a1a2e')
        name_label.pack(pady=5)

        # Role (SMALLER FONT: 11 instead of 12)
        role_label = Label(card_frame, text=dev_info["role"], 
                          font=("times new roman", 11, "italic"),
                          fg="#e94560", bg='#1a1a2e')
        role_label.pack(pady=2)

        # Links frame
        links_frame = Frame(card_frame, bg='#1a1a2e')
        links_frame.pack(pady=8)

        # LinkedIn button (SMALLER: font 9, width 11)
        linkedin_btn = Button(links_frame, text="🔗 LinkedIn", 
                            font=("times new roman", 9, "bold"),
                            bg="#0077b5", fg="white", 
                            cursor="hand2", bd=0, padx=12, pady=6,
                            width=11,
                            command=lambda url=dev_info["linkedin"]: self.open_link(url))
        linkedin_btn.grid(row=0, column=0, padx=4, pady=5)

        # GitHub button (SMALLER: font 9, width 11)
        github_btn = Button(links_frame, text="💻 GitHub", 
                           font=("times new roman", 9, "bold"),
                           bg="#333333", fg="white", 
                           cursor="hand2", bd=0, padx=12, pady=6,
                           width=11,
                           command=lambda url=dev_info["github"]: self.open_link(url))
        github_btn.grid(row=0, column=1, padx=4, pady=5)

        # Hover effects
        linkedin_btn.bind("<Enter>", lambda e: linkedin_btn.config(bg="#005582"))
        linkedin_btn.bind("<Leave>", lambda e: linkedin_btn.config(bg="#0077b5"))
        
        github_btn.bind("<Enter>", lambda e: github_btn.config(bg="#1a1a1a"))
        github_btn.bind("<Leave>", lambda e: github_btn.config(bg="#333333"))

    def open_link(self, url):
        """Open URL in default web browser"""
        try:
            webbrowser.open(url)
        except Exception as e:
            messagebox.showerror("Error", f"Could not open link:\n{str(e)}")

# Run 
if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()