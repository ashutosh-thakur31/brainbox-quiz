import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from auth import Auth

class QuizSystem:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Quiz Management System")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # Center the window
        self.center_window()
        
        # Initialize database
        self.db = Database()
        
        # Initialize auth system
        self.auth = Auth(self.db, self.show_main_menu)
        
        # Show main menu
        self.show_main_menu()
    
    def center_window(self):
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry('{}x{}+{}+{}'.format(width, height, x, y))
    
    def show_main_menu(self):
        self.clear_window()
        
        # Title
        title_label = ttk.Label(self.root, text="QUIZ MANAGEMENT SYSTEM", 
                               font=('Arial', 18, 'bold'))
        title_label.pack(pady=30)
        
        # Subtitle
        subtitle_label = ttk.Label(self.root, text="Welcome to the Quiz System", 
                                  font=('Arial', 12))
        subtitle_label.pack(pady=10)
        
        # Main frame
        main_frame = ttk.Frame(self.root, padding="30")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Buttons
        ttk.Button(main_frame, text="Login / Register", 
                  command=self.show_auth_window, width=25).pack(pady=15)
        ttk.Button(main_frame, text="Exit", 
                  command=self.exit_app, width=25).pack(pady=15)
        
        # Footer
        footer_label = ttk.Label(self.root, text="Developed with Python & Tkinter", 
                                font=('Arial', 10))
        footer_label.pack(side=tk.BOTTOM, pady=10)
    
    def show_auth_window(self):
        self.auth.show_login_window(self.root)
    
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def exit_app(self):
        if messagebox.askokcancel("Exit", "Are you sure you want to exit?"):
            self.root.quit()
            self.root.destroy()
    
    def run(self):
        self.root.mainloop()

def main():
    try:
        app = QuizSystem()
        app.run()
    except Exception as e:
        messagebox.showerror("Error", f"Application failed to start: {str(e)}")

if __name__ == "__main__":
    main()