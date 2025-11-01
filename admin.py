# python main.py 
# run that file for execution
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import sqlite3
from utils import show_pie_chart

class Admin:
    def __init__(self, db, show_main_menu_callback):
        self.db = db
        self.show_main_menu_callback = show_main_menu_callback
    
    def show_admin_dashboard(self, parent):
        self.parent = parent
        self.clear_window()
        
        # Title
        title_label = ttk.Label(parent, text="ADMIN DASHBOARD", 
                               font=('Arial', 16, 'bold'))
        title_label.pack(pady=20)
        
        # Buttons frame
        buttons_frame = ttk.Frame(parent, padding="20")
        buttons_frame.pack(fill=tk.BOTH, expand=True)
        
        # Row 1
        ttk.Button(buttons_frame, text="Add New User", 
                  command=self.add_user, width=20).grid(row=0, column=0, pady=10, padx=5)
        ttk.Button(buttons_frame, text="Delete User", 
                  command=self.delete_user, width=20).grid(row=0, column=1, pady=10, padx=5)
        ttk.Button(buttons_frame, text="Add New Question", 
                  command=self.add_question, width=20).grid(row=0, column=2, pady=10, padx=5)
        
        # Row 2
        ttk.Button(buttons_frame, text="Delete Question", 
                  command=self.delete_question, width=20).grid(row=1, column=0, pady=10, padx=5)
        ttk.Button(buttons_frame, text="View All Users", 
                  command=self.view_all_users, width=20).grid(row=1, column=1, pady=10, padx=5)
        ttk.Button(buttons_frame, text="View Individual Performance", 
                  command=self.view_individual_performance, width=20).grid(row=1, column=2, pady=10, padx=5)
        
        # Row 3
        ttk.Button(buttons_frame, text="View All Performance", 
                  command=self.view_all_performance, width=20).grid(row=2, column=0, pady=10, padx=5)
        ttk.Button(buttons_frame, text="Logout", 
                  command=self.logout, width=20).grid(row=2, column=1, pady=10, padx=5)
    
    def clear_window(self):
        for widget in self.parent.winfo_children():
            widget.destroy()
    
    def add_user(self):
        add_window = tk.Toplevel(self.parent)
        add_window.title("Add New User")
        add_window.geometry("400x350")
        add_window.resizable(False, False)
        add_window.transient(self.parent)
        add_window.grab_set()
        
        frame = ttk.Frame(add_window, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Add New User", font=('Arial', 14, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)
        
        ttk.Label(frame, text="UID:").grid(row=1, column=0, sticky=tk.W, pady=5)
        uid_entry = ttk.Entry(frame, width=25)
        uid_entry.grid(row=1, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="Full Name:").grid(row=2, column=0, sticky=tk.W, pady=5)
        name_entry = ttk.Entry(frame, width=25)
        name_entry.grid(row=2, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="Mobile Number:").grid(row=3, column=0, sticky=tk.W, pady=5)
        mobile_entry = ttk.Entry(frame, width=25)
        mobile_entry.grid(row=3, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="Password:").grid(row=4, column=0, sticky=tk.W, pady=5)
        password_entry = ttk.Entry(frame, width=25)
        password_entry.grid(row=4, column=1, pady=5, padx=5)
        
        def add_user():
            uid = uid_entry.get().strip()
            name = name_entry.get().strip()
            mobile = mobile_entry.get().strip()
            password = password_entry.get().strip()
            
            if not all([uid, name, mobile, password]):
                messagebox.showerror("Error", "All fields are required!")
                return
            
            conn = self.db.get_connection()
            cursor = conn.cursor()
            try:
                cursor.execute("INSERT INTO users (uid, name, password, mobile) VALUES (?, ?, ?, ?)", 
                             (uid, name, password, mobile))
                conn.commit()
                messagebox.showinfo("Success", "User added successfully!")
                add_window.destroy()
            except sqlite3.IntegrityError:
                messagebox.showerror("Error", "UID already exists!")
            finally:
                conn.close()
        
        ttk.Button(frame, text="Add User", command=add_user).grid(row=5, column=0, columnspan=2, pady=20)
        ttk.Button(frame, text="Cancel", command=add_window.destroy).grid(row=6, column=0, columnspan=2, pady=5)
    
    def delete_user(self):
        uid = simpledialog.askstring("Delete User", "Enter UID to delete:")
        if uid:
            if uid == 'admin':
                messagebox.showerror("Error", "Cannot delete admin user!")
                return
            
            conn = self.db.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM users WHERE uid=?", (uid,))
            user = cursor.fetchone()
            
            if user:
                if messagebox.askyesno("Confirm", f"Are you sure you want to delete user '{user[0]}'?"):
                    cursor.execute("DELETE FROM users WHERE uid=?", (uid,))
                    cursor.execute("DELETE FROM results WHERE uid=?", (uid,))
                    conn.commit()
                    messagebox.showinfo("Success", "User deleted successfully!")
            else:
                messagebox.showerror("Error", "User not found!")
            conn.close()
    
    def add_question(self):
        add_window = tk.Toplevel(self.parent)
        add_window.title("Add New Question")
        add_window.geometry("500x500")
        add_window.resizable(False, False)
        add_window.transient(self.parent)
        add_window.grab_set()
        
        frame = ttk.Frame(add_window, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Add New Question", font=('Arial', 14, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)
        
        ttk.Label(frame, text="Question:").grid(row=1, column=0, sticky=tk.W, pady=5)
        question_entry = tk.Text(frame, width=40, height=3)
        question_entry.grid(row=1, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="Option A:").grid(row=2, column=0, sticky=tk.W, pady=5)
        a_entry = ttk.Entry(frame, width=25)
        a_entry.grid(row=2, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="Option B:").grid(row=3, column=0, sticky=tk.W, pady=5)
        b_entry = ttk.Entry(frame, width=25)
        b_entry.grid(row=3, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="Option C:").grid(row=4, column=0, sticky=tk.W, pady=5)
        c_entry = ttk.Entry(frame, width=25)
        c_entry.grid(row=4, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="Option D:").grid(row=5, column=0, sticky=tk.W, pady=5)
        d_entry = ttk.Entry(frame, width=25)
        d_entry.grid(row=5, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="Correct Answer:").grid(row=6, column=0, sticky=tk.W, pady=5)
        correct_var = tk.StringVar()
        correct_frame = ttk.Frame(frame)
        correct_frame.grid(row=6, column=1, pady=5, padx=5)
        ttk.Radiobutton(correct_frame, text="A", variable=correct_var, value="a").pack(side=tk.LEFT)
        ttk.Radiobutton(correct_frame, text="B", variable=correct_var, value="b").pack(side=tk.LEFT)
        ttk.Radiobutton(correct_frame, text="C", variable=correct_var, value="c").pack(side=tk.LEFT)
        ttk.Radiobutton(correct_frame, text="D", variable=correct_var, value="d").pack(side=tk.LEFT)
        
        def add_question():
            question = question_entry.get("1.0", tk.END).strip()
            a = a_entry.get().strip()
            b = b_entry.get().strip()
            c = c_entry.get().strip()
            d = d_entry.get().strip()
            correct = correct_var.get()
            
            if not all([question, a, b, c, d, correct]):
                messagebox.showerror("Error", "All fields are required!")
                return
            
            conn = self.db.get_connection()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO questions (question, option_a, option_b, option_c, option_d, correct_answer) VALUES (?, ?, ?, ?, ?, ?)",
                         (question, a, b, c, d, correct))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Question added successfully!")
            add_window.destroy()
        
        ttk.Button(frame, text="Add Question", command=add_question).grid(row=7, column=0, columnspan=2, pady=20)
        ttk.Button(frame, text="Cancel", command=add_window.destroy).grid(row=8, column=0, columnspan=2, pady=5)
    
    def delete_question(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, question FROM questions")
        questions = cursor.fetchall()
        conn.close()
        
        if not questions:
            messagebox.showinfo("Info", "No questions found!")
            return
        
        delete_window = tk.Toplevel(self.parent)
        delete_window.title("Delete Question")
        delete_window.geometry("600x400")
        delete_window.transient(self.parent)
        
        tree_frame = ttk.Frame(delete_window)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Create scrollbar
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree = ttk.Treeview(tree_frame, columns=('ID', 'Question'), show='headings', yscrollcommand=scrollbar.set)
        tree.heading('ID', text='ID')
        tree.heading('Question', text='Question')
        tree.column('ID', width=50)
        tree.column('Question', width=500)
        
        for qid, qtext in questions:
            tree.insert('', 'end', values=(qid, qtext))
        
        tree.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=tree.yview)
        
        def delete_selected():
            selected = tree.selection()
            if not selected:
                messagebox.showwarning("Warning", "Please select a question to delete!")
                return
            
            item = tree.item(selected[0])
            qid = item['values'][0]
            qtext = item['values'][1]
            
            if messagebox.askyesno("Confirm", f"Are you sure you want to delete this question?\n\n{qtext}"):
                conn = self.db.get_connection()
                cursor = conn.cursor()
                cursor.execute("DELETE FROM questions WHERE id=?", (qid,))
                conn.commit()
                conn.close()
                tree.delete(selected[0])
                messagebox.showinfo("Success", "Question deleted successfully!")
        
        button_frame = ttk.Frame(tree_frame)
        button_frame.pack(pady=10)
        
        ttk.Button(button_frame, text="Delete Selected", command=delete_selected).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Close", command=delete_window.destroy).pack(side=tk.LEFT, padx=5)
    
    def view_all_users(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT uid, name, mobile, attempts FROM users WHERE uid != 'admin'")
        users = cursor.fetchall()
        conn.close()
        
        users_window = tk.Toplevel(self.parent)
        users_window.title("All Registered Users")
        users_window.geometry("700x400")
        users_window.transient(self.parent)
        
        tree_frame = ttk.Frame(users_window)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Create scrollbar
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree = ttk.Treeview(tree_frame, columns=('UID', 'Name', 'Mobile', 'Attempts'), show='headings', yscrollcommand=scrollbar.set)
        tree.heading('UID', text='UID')
        tree.heading('Name', text='Name')
        tree.heading('Mobile', text='Mobile')
        tree.heading('Attempts', text='Quiz Attempts')
        
        for user in users:
            tree.insert('', 'end', values=user)
        
        tree.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=tree.yview)
        
        ttk.Button(tree_frame, text="Close", command=users_window.destroy).pack(pady=10)
    
    def view_individual_performance(self):
        uid = simpledialog.askstring("View Performance", "Enter Student UID:")
        if uid:
            conn = self.db.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM users WHERE uid=?", (uid,))
            user = cursor.fetchone()
            
            if not user:
                messagebox.showerror("Error", "User not found!")
                conn.close()
                return
            
            cursor.execute("SELECT timestamp, score, total_questions FROM results WHERE uid=? ORDER BY timestamp DESC", (uid,))
            results = cursor.fetchall()
            conn.close()
            
            if not results:
                messagebox.showinfo("Info", "No quiz attempts found for this user!")
                return
            
            perf_window = tk.Toplevel(self.parent)
            perf_window.title(f"Performance - {user[0]}")
            perf_window.geometry("600x400")
            perf_window.transient(self.parent)
            
            tree_frame = ttk.Frame(perf_window)
            tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
            
            # Create scrollbar
            scrollbar = ttk.Scrollbar(tree_frame)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            
            tree = ttk.Treeview(tree_frame, columns=('Date', 'Score', 'Percentage'), show='headings', yscrollcommand=scrollbar.set)
            tree.heading('Date', text='Date')
            tree.heading('Score', text='Score')
            tree.heading('Percentage', text='Percentage')
            
            total_score = 0
            total_questions = 0
            
            for ts, score, total in results:
                percentage = (score/total)*100
                tree.insert('', 'end', values=(ts, f"{score}/{total}", f"{percentage:.1f}%"))
                total_score += score
                total_questions += total
            
            tree.pack(fill=tk.BOTH, expand=True)
            scrollbar.config(command=tree.yview)
            
            # Overall performance
            if total_questions > 0:
                overall_percentage = (total_score/total_questions)*100
                ttk.Label(tree_frame, text=f"Overall Performance: {overall_percentage:.1f}%", 
                         font=('Arial', 11, 'bold')).pack(pady=10)
            
            ttk.Button(tree_frame, text="Close", command=perf_window.destroy).pack(pady=10)
    
    def view_all_performance(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT u.uid, u.name, COUNT(r.id), 
                   CASE WHEN COUNT(r.id) > 0 THEN AVG(r.score * 100.0 / r.total_questions) ELSE 0 END
            FROM users u 
            LEFT JOIN results r ON u.uid = r.uid 
            WHERE u.uid != 'admin'
            GROUP BY u.uid, u.name
        ''')
        performance = cursor.fetchall()
        conn.close()
        
        perf_window = tk.Toplevel(self.parent)
        perf_window.title("All Users Performance")
        perf_window.geometry("700x400")
        perf_window.transient(self.parent)
        
        tree_frame = ttk.Frame(perf_window)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Create scrollbar
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree = ttk.Treeview(tree_frame, columns=('UID', 'Name', 'Attempts', 'Avg Score %'), show='headings', yscrollcommand=scrollbar.set)
        tree.heading('UID', text='UID')
        tree.heading('Name', text='Name')
        tree.heading('Attempts', text='Quiz Attempts')
        tree.heading('Avg Score %', text='Average Score %')
        
        for uid, name, attempts, avg_score in performance:
            avg_display = f"{avg_score:.1f}%" if attempts > 0 else "No attempts"
            attempts_display = attempts if attempts > 0 else "No attempts"
            tree.insert('', 'end', values=(uid, name, attempts_display, avg_display))
        
        tree.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=tree.yview)
        
        ttk.Button(tree_frame, text="Close", command=perf_window.destroy).pack(pady=10)
    
    def logout(self):
        self.show_main_menu_callback()