import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

class Auth:
    def __init__(self, db, show_main_menu_callback):
        self.db = db
        self.show_main_menu_callback = show_main_menu_callback
    
    def show_login_window(self, parent):
        self.parent = parent
        self.clear_window()
        
        # Title
        title_label = ttk.Label(parent, text="QUIZ MANAGEMENT SYSTEM", 
                               font=('Arial', 16, 'bold'))
        title_label.pack(pady=20)
        
        # Main frame
        main_frame = ttk.Frame(parent, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Login options
        ttk.Button(main_frame, text="Student Login", 
                  command=self.student_login, width=20).pack(pady=10)
        ttk.Button(main_frame, text="Student Register", 
                  command=self.student_register, width=20).pack(pady=10)
        ttk.Button(main_frame, text="Forgot Password", 
                  command=self.forgot_password, width=20).pack(pady=10)
        ttk.Button(main_frame, text="Admin Login", 
                  command=self.admin_login, width=20).pack(pady=10)
        ttk.Button(main_frame, text="Back", 
                  command=self.show_main_menu_callback, width=20).pack(pady=20)
    
    def clear_window(self):
        for widget in self.parent.winfo_children():
            widget.destroy()
    
    def student_login(self):
        login_window = tk.Toplevel(self.parent)
        login_window.title("Student Login")
        login_window.geometry("400x300")
        login_window.resizable(False, False)
        login_window.transient(self.parent)
        login_window.grab_set()
        
        ttk.Label(login_window, text="Student Login", font=('Arial', 14, 'bold')).pack(pady=20)
        
        frame = ttk.Frame(login_window, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="UID:").grid(row=0, column=0, sticky=tk.W, pady=5)
        uid_entry = ttk.Entry(frame, width=25)
        uid_entry.grid(row=0, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="Password:").grid(row=1, column=0, sticky=tk.W, pady=5)
        password_entry = ttk.Entry(frame, width=25, show="*")
        password_entry.grid(row=1, column=1, pady=5, padx=5)
        
        def login():
            uid = uid_entry.get().strip()
            password = password_entry.get().strip()
            
            if not uid or not password:
                messagebox.showerror("Error", "Please enter both UID and Password!")
                return
            
            conn = self.db.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT name, password FROM users WHERE uid = ? AND uid != 'admin'", (uid,))
            user = cursor.fetchone()
            conn.close()
            
            if user and user[1] == password:
                messagebox.showinfo("Success", f"Welcome {user[0]}!")
                login_window.destroy()
                from student import Student
                student = Student(self.db, self.show_main_menu_callback)
                student.show_student_dashboard(self.parent, uid)
            else:
                messagebox.showerror("Error", "Invalid UID or Password!")
        
        ttk.Button(frame, text="Login", command=login).grid(row=2, column=0, columnspan=2, pady=20)
        ttk.Button(frame, text="Cancel", command=login_window.destroy).grid(row=3, column=0, columnspan=2, pady=5)
    
    def student_register(self):
        register_window = tk.Toplevel(self.parent)
        register_window.title("Student Registration")
        register_window.geometry("500x400")
        register_window.resizable(False, False)
        register_window.transient(self.parent)
        register_window.grab_set()
        
        ttk.Label(register_window, text="Student Registration", font=('Arial', 14, 'bold')).pack(pady=20)
        
        frame = ttk.Frame(register_window, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="UID:").grid(row=0, column=0, sticky=tk.W, pady=5)
        uid_entry = ttk.Entry(frame, width=25)
        uid_entry.grid(row=0, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="Full Name:").grid(row=1, column=0, sticky=tk.W, pady=5)
        name_entry = ttk.Entry(frame, width=25)
        name_entry.grid(row=1, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="Mobile Number:").grid(row=2, column=0, sticky=tk.W, pady=5)
        mobile_entry = ttk.Entry(frame, width=25)
        mobile_entry.grid(row=2, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="Password:").grid(row=3, column=0, sticky=tk.W, pady=5)
        password_entry = ttk.Entry(frame, width=25, show="*")
        password_entry.grid(row=3, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="Confirm Password:").grid(row=4, column=0, sticky=tk.W, pady=5)
        confirm_entry = ttk.Entry(frame, width=25, show="*")
        confirm_entry.grid(row=4, column=1, pady=5, padx=5)
        
        def register():
            uid = uid_entry.get().strip()
            name = name_entry.get().strip()
            mobile = mobile_entry.get().strip()
            password = password_entry.get().strip()
            confirm = confirm_entry.get().strip()
            
            if not all([uid, name, mobile, password, confirm]):
                messagebox.showerror("Error", "All fields are required!")
                return
            
            if password != confirm:
                messagebox.showerror("Error", "Passwords don't match!")
                return
            
            conn = self.db.get_connection()
            cursor = conn.cursor()
            try:
                cursor.execute("INSERT INTO users (uid, name, password, mobile) VALUES (?, ?, ?, ?)", 
                             (uid, name, password, mobile))
                conn.commit()
                messagebox.showinfo("Success", "Registration successful! You can now login.")
                register_window.destroy()
            except sqlite3.IntegrityError:
                messagebox.showerror("Error", "UID already exists! Please choose a different UID.")
            finally:
                conn.close()
        
        ttk.Button(frame, text="Register", command=register).grid(row=5, column=0, columnspan=2, pady=20)
        ttk.Button(frame, text="Cancel", command=register_window.destroy).grid(row=6, column=0, columnspan=2, pady=5)
    
    def forgot_password(self):
        forgot_window = tk.Toplevel(self.parent)
        forgot_window.title("Forgot Password")
        forgot_window.geometry("400x300")
        forgot_window.resizable(False, False)
        forgot_window.transient(self.parent)
        forgot_window.grab_set()
        
        ttk.Label(forgot_window, text="Forgot Password", font=('Arial', 14, 'bold')).pack(pady=20)
        
        frame = ttk.Frame(forgot_window, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="UID:").grid(row=0, column=0, sticky=tk.W, pady=5)
        uid_entry = ttk.Entry(frame, width=25)
        uid_entry.grid(row=0, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="Mobile Number:").grid(row=1, column=0, sticky=tk.W, pady=5)
        mobile_entry = ttk.Entry(frame, width=25)
        mobile_entry.grid(row=1, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="New Password:").grid(row=2, column=0, sticky=tk.W, pady=5)
        new_pass_entry = ttk.Entry(frame, width=25, show="*")
        new_pass_entry.grid(row=2, column=1, pady=5, padx=5)
        
        def reset_password():
            uid = uid_entry.get().strip()
            mobile = mobile_entry.get().strip()
            new_pass = new_pass_entry.get().strip()
            
            if not all([uid, mobile, new_pass]):
                messagebox.showerror("Error", "All fields are required!")
                return
            
            conn = self.db.get_connection()
            cursor = conn.cursor()
            
            if uid == 'admin':
                cursor.execute("SELECT mobile FROM users WHERE uid='admin'")
                admin = cursor.fetchone()
                if admin and admin[0] == mobile:
                    cursor.execute("UPDATE users SET password=? WHERE uid='admin'", (new_pass,))
                    conn.commit()
                    messagebox.showinfo("Success", "Admin password reset successful!")
                    forgot_window.destroy()
                else:
                    messagebox.showerror("Error", "Invalid mobile number for admin!")
            else:
                cursor.execute("SELECT name, mobile FROM users WHERE uid=?", (uid,))
                user = cursor.fetchone()
                if user and user[1] == mobile:
                    cursor.execute("UPDATE users SET password=? WHERE uid=?", (new_pass, uid))
                    conn.commit()
                    messagebox.showinfo("Success", "Password reset successful!")
                    forgot_window.destroy()
                else:
                    messagebox.showerror("Error", "Invalid UID or Mobile Number!")
            
            conn.close()
        
        ttk.Button(frame, text="Reset Password", command=reset_password).grid(row=3, column=0, columnspan=2, pady=20)
        ttk.Button(frame, text="Cancel", command=forgot_window.destroy).grid(row=4, column=0, columnspan=2, pady=5)
    
    def admin_login(self):
        login_window = tk.Toplevel(self.parent)
        login_window.title("Admin Login")
        login_window.geometry("400x300")
        login_window.resizable(False, False)
        login_window.transient(self.parent)
        login_window.grab_set()
        
        ttk.Label(login_window, text="Admin Login", font=('Arial', 14, 'bold')).pack(pady=20)
        
        frame = ttk.Frame(login_window, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Admin ID:").grid(row=0, column=0, sticky=tk.W, pady=5)
        admin_entry = ttk.Entry(frame, width=25)
        admin_entry.grid(row=0, column=1, pady=5, padx=5)
        admin_entry.insert(0, "admin")
        
        ttk.Label(frame, text="Password:").grid(row=1, column=0, sticky=tk.W, pady=5)
        password_entry = ttk.Entry(frame, width=25, show="*")
        password_entry.grid(row=1, column=1, pady=5, padx=5)
        password_entry.insert(0, "python")
        
        def login():
            admin_id = admin_entry.get().strip()
            password = password_entry.get().strip()
            
            if admin_id == 'admin' and password == 'python':
                messagebox.showinfo("Success", "Welcome Administrator!")
                login_window.destroy()
                from admin import Admin
                admin = Admin(self.db, self.show_main_menu_callback)
                admin.show_admin_dashboard(self.parent)
            else:
                messagebox.showerror("Error", "Invalid Admin ID or Password!")
        
        ttk.Button(frame, text="Login", command=login).grid(row=2, column=0, columnspan=2, pady=20)
        ttk.Button(frame, text="Cancel", command=login_window.destroy).grid(row=3, column=0, columnspan=2, pady=5)