import os
from tkinter import *
from tkinter import ttk, scrolledtext
from PIL import Image, ImageTk
from tkinter import messagebox
from datetime import datetime
import re

# Making class
class Helpdesk:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1552x790+0+0")
        self.root.title("Face Recognition System -- Help Desk")

        # Heading 
        title_lbl = Label(self.root, text="HELP DESK - AI ASSISTANT", 
                         font=("times new roman", 35, "bold"), 
                         bg="#DD457F", fg="#15EC23")
        title_lbl.place(x=0, y=0, width=1552, height=45)

        # Background
        try:
            img4 = Image.open(r"D:\Student Face Recog system\Images\help_desk_background.jpg")
            img4 = img4.resize((1552, 750), Image.Resampling.LANCZOS)
            self.photoimg4 = ImageTk.PhotoImage(img4)
            bg_img4 = Label(self.root, image=self.photoimg4)
            bg_img4.place(x=0, y=45, width=1552, height=750)
        except:
            bg_img4 = Label(self.root, bg="#1a1a2e")
            bg_img4.place(x=0, y=45, width=1552, height=750)

        # Main Chat Frame
        chat_main_frame = Frame(self.root, bd=3, relief=RIDGE, bg='white')
        chat_main_frame.place(x=250, y=100, width=1050, height=650)

        # Header Frame
        header_frame = Frame(chat_main_frame, bg='#4A90E2', height=60)
        header_frame.pack(fill=X)

        header_label = Label(header_frame, 
                           text="🤖 Face Recognition System Assistant",
                           font=("Arial", 18, "bold"),
                           bg='#4A90E2', fg='white')
        header_label.pack(pady=15)

        # Chat Display Area (ScrolledText)
        self.chat_display = scrolledtext.ScrolledText(
            chat_main_frame,
            wrap=WORD,
            width=80,
            height=25,
            font=("Arial", 11),
            bg='#f5f5f5',
            state=DISABLED
        )
        self.chat_display.pack(padx=10, pady=10, fill=BOTH, expand=True)

        # Configure tags for styling
        self.chat_display.tag_config('user', foreground='#0066cc', font=("Arial", 11, "bold"))
        self.chat_display.tag_config('bot', foreground='#2d862d', font=("Arial", 11, "bold"))
        self.chat_display.tag_config('timestamp', foreground='gray', font=("Arial", 9))

        # Input Frame
        input_frame = Frame(chat_main_frame, bg='white')
        input_frame.pack(fill=X, padx=10, pady=5)

        # User Input Entry
        self.user_input = Entry(input_frame, 
                                font=("Arial", 12),
                                bd=2,
                                relief=RIDGE)
        self.user_input.pack(side=LEFT, fill=X, expand=True, padx=(0, 10))
        self.user_input.bind('<Return>', lambda e: self.send_message())

        # Send Button
        send_btn = Button(input_frame, 
                         text="Send",
                         font=("Arial", 12, "bold"),
                         bg="#4A90E2",
                         fg="white",
                         cursor="hand2",
                         width=10,
                         command=self.send_message)
        send_btn.pack(side=RIGHT)

        # Quick Action Buttons Frame
        quick_frame = Frame(chat_main_frame, bg='white')
        quick_frame.pack(fill=X, padx=10, pady=5)

        quick_label = Label(quick_frame, text="Quick Help:", 
                           font=("Arial", 10, "bold"), bg='white')
        quick_label.pack(side=LEFT, padx=5)

        quick_buttons = [
            ("📚 Getting Started", "getting started"),
            ("👤 Add Student", "add student"),
            ("📸 Take Photos", "take photos"),
            ("🎓 Train Model", "train model"),
            ("👁️ Face Recognition", "face recognition"),
            ("📊 Attendance", "attendance")
        ]

        for btn_text, command in quick_buttons:
            btn = Button(quick_frame, 
                        text=btn_text,
                        font=("Arial", 8),
                        bg="#e0e0e0",
                        cursor="hand2",
                        command=lambda cmd=command: self.quick_help(cmd))
            btn.pack(side=LEFT, padx=3)

        # Knowledge Base - FAQ Dictionary
        self.knowledge_base = {
            # Getting Started
            'getting started': """📚 GETTING STARTED WITH FACE RECOGNITION SYSTEM

Follow these steps:
1️⃣ Add student details (Student Details button)
2️⃣ Take photo samples (100 photos per student)
3️⃣ Train the model (Train Data button)
4️⃣ Start face recognition (Face Detector button)
5️⃣ View attendance records (Attendance button)

The system uses facial recognition to mark attendance automatically!""",
            
            # Student Management
            'add student': """👤 HOW TO ADD A STUDENT

1. Click "Student Details" button on main screen
2. Fill in all required fields:
   - Registration Number (must be unique)
   - Full Name
   - Roll Number
   - Department
   - Year & Semester
   - Contact details
3. Click "Save" button
4. Select "Take Photo Sample" radio button
5. Click "Take Photo Sample" button to capture face images

✅ Student added successfully!""",
            
            'student details': """👥 STUDENT MANAGEMENT FEATURES

• Add: Create new student records
• Update: Modify existing student information
• Delete: Remove student records
• Search: Find students by registration/phone
• View All: Display all registered students

💡 Tip: Registration number is the unique identifier!""",
            
            # Photo Capture
            'take photos': """📸 TAKING PHOTO SAMPLES

1. Fill student details and click "Save"
2. Select "Take Photo Sample" option
3. Click "Take Photo Sample" button
4. Camera will open with 2 windows:
   - Camera Feed (full view)
   - Cropped Face (detected face)
5. Look directly at camera
6. System captures 100 images automatically
7. Press ENTER to stop early or wait for completion

✨ Tips for best results:
• Good lighting
• Face the camera directly
• Remove glasses if detection fails
• Stay centered in frame""",
            
            # Training
            'train model': """🎓 TRAINING THE FACE RECOGNITION MODEL

1. Ensure photo samples are captured for all students
2. Click "Train Data" button on main screen
3. System will:
   - Load all face images from data folder
   - Process and analyze facial features
   - Create classifier.xml file
   - Generate ID mapping (reg_to_id.pkl)
4. Wait for "Training completed" message

⏱️ Training time depends on number of students
📁 Files created: classifier.xml, reg_to_id.pkl""",
            
            # Face Recognition
            'face recognition': """👁️ USING FACE RECOGNITION

1. Ensure model is trained first
2. Click "Face Detector" button
3. Click "Face Recognition" in new window
4. Camera opens and starts recognizing faces
5. When face detected:
   - Green box = Recognized (shows name, roll, dept)
   - Red box = Unknown face or low confidence
6. Attendance is marked automatically
7. Press 'Q' to quit

🎯 Recognition confidence must be >77% for attendance
📝 Attendance saved in: Attendance/Attendance_YYYY-MM-DD.csv""",
            
            # Attendance
            'attendance': """📊 ATTENDANCE MANAGEMENT

View Attendance:
• Click "Student Attendance" button
• Import CSV to view attendance records
• Search and filter attendance data

Export Attendance:
• Click "Export csv" to save attendance
• Choose location and filename
• Opens in Excel/CSV viewer

File Format:
Registration, Roll, Name, Department, Date, Time

📁 Location: Attendance folder
📅 One file per day: Attendance_YYYY-MM-DD.csv""",
            
            # Troubleshooting
            'camera not working': """📷 CAMERA TROUBLESHOOTING

If camera doesn't open:
1. Close apps using camera (Zoom, Teams, Skype)
2. Check camera permissions in Windows settings
3. Try running as administrator
4. Restart your computer
5. Check if camera works in other apps

🔧 System tries camera index 0 first, then index 1""",
            
            'error': """❌ COMMON ERRORS & SOLUTIONS

"No faces detected":
→ Improve lighting, face camera directly

"Training failed":
→ Ensure photo samples exist in data folder

"Face not recognized":
→ Retrain model with more/better photos
→ Check lighting conditions

"File not found":
→ Ensure all required files are in correct folders""",
            
            # System Info
            'system requirements': """💻 SYSTEM REQUIREMENTS

Minimum Requirements:
• Windows 7/8/10/11
• Python 3.7+
• Webcam (built-in or external)
• 4GB RAM minimum
• 500MB free disk space

Required Libraries:
• OpenCV (cv2)
• PIL (Pillow)
• NumPy
• tkinter (included with Python)
• MySQL connector""",
            
            'about': """ℹ️ ABOUT THE SYSTEM

Face Recognition Attendance System v1.0

This system uses advanced facial recognition technology to:
✓ Automatically mark student attendance
✓ Reduce manual attendance errors
✓ Save time for teachers and administrators
✓ Generate attendance reports

Developed using:
• OpenCV for face detection/recognition
• Python & Tkinter for GUI
• MySQL for database management

For technical support, contact the development team."""
        }

        # Display welcome message
        self.display_welcome()

    def display_welcome(self):
        """Display welcome message when chat opens"""
        welcome_msg = """👋 Welcome to Face Recognition System Help Desk!

I'm here to help you with:
• Getting started with the system
• Student management
• Photo capture and training
• Face recognition
• Attendance tracking
• Troubleshooting

Type your question or click a quick help button below!"""
        
        self.add_message("Bot", welcome_msg)

    def add_message(self, sender, message):
        """Add a message to the chat display"""
        self.chat_display.config(state=NORMAL)
        
        # Add timestamp
        timestamp = datetime.now().strftime("%I:%M %p")
        
        if sender == "Bot":
            self.chat_display.insert(END, f"🤖 Assistant ", 'bot')
        else:
            self.chat_display.insert(END, f"👤 You ", 'user')
        
        self.chat_display.insert(END, f"({timestamp})\n", 'timestamp')
        self.chat_display.insert(END, f"{message}\n\n")
        
        self.chat_display.config(state=DISABLED)
        self.chat_display.see(END)

    def send_message(self):
        """Handle user message sending"""
        user_message = self.user_input.get().strip()
        
        if not user_message:
            return
        
        # Display user message
        self.add_message("You", user_message)
        
        # Clear input
        self.user_input.delete(0, END)
        
        # Get bot response
        bot_response = self.get_response(user_message)
        
        # Display bot response
        self.add_message("Bot", bot_response)

    def quick_help(self, topic):
        """Handle quick help button clicks"""
        if topic in self.knowledge_base:
            self.add_message("Bot", self.knowledge_base[topic])
        else:
            self.add_message("Bot", "Sorry, I don't have information about that topic yet.")

    def get_response(self, user_message):
        """Generate bot response based on user message"""
        user_message_lower = user_message.lower()
        
        # Check for greetings
        if any(word in user_message_lower for word in ['hi', 'hello', 'hey', 'greetings']):
            return "Hello! 👋 How can I help you with the Face Recognition System today?"
        
        # Check for thanks
        if any(word in user_message_lower for word in ['thank', 'thanks', 'appreciate']):
            return "You're welcome! 😊 Feel free to ask if you need anything else!"
        
        # Search knowledge base
        for key, value in self.knowledge_base.items():
            if key in user_message_lower:
                return value
        
        # Check for specific keywords
        if 'photo' in user_message_lower or 'picture' in user_message_lower:
            return self.knowledge_base['take photos']
        
        if 'train' in user_message_lower:
            return self.knowledge_base['train model']
        
        if 'recognize' in user_message_lower or 'detect' in user_message_lower:
            return self.knowledge_base['face recognition']
        
        if 'attendance' in user_message_lower:
            return self.knowledge_base['attendance']
        
        if 'student' in user_message_lower:
            return self.knowledge_base['student details']
        
        if 'camera' in user_message_lower:
            return self.knowledge_base['camera not working']
        
        if 'error' in user_message_lower or 'problem' in user_message_lower:
            return self.knowledge_base['error']
        
        if 'requirement' in user_message_lower or 'system' in user_message_lower:
            return self.knowledge_base['system requirements']
        
        if 'about' in user_message_lower:
            return self.knowledge_base['about']
        
        # Default response
        return """I'm not sure I understand. Here are some topics I can help with:

📚 Getting Started - How to use the system
👤 Student Management - Add/update student details
📸 Photo Capture - Taking face samples
🎓 Model Training - Training the recognition model
👁️ Face Recognition - Using face detection
📊 Attendance - Managing attendance records
🔧 Troubleshooting - Fixing common issues

Please ask about any of these topics or use the quick help buttons!"""

# Run 
if __name__ == "__main__":
    root = Tk()
    obj = Helpdesk(root)
    root.mainloop()