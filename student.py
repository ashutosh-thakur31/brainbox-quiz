import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from utils import show_pie_chart

class Student:
    def __init__(self, db, show_main_menu_callback):
        self.db = db
        self.show_main_menu_callback = show_main_menu_callback
    
    def show_student_dashboard(self, parent, uid):
        self.parent = parent
        self.uid = uid
        self.clear_window()
        
        # Get student name
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM users WHERE uid=?", (self.uid,))
        name = cursor.fetchone()[0]
        conn.close()
        
        # Welcome label
        welcome_label = ttk.Label(parent, text=f"Welcome {name}!", 
                                 font=('Arial', 16, 'bold'))
        welcome_label.pack(pady=20)
        
        # Buttons frame
        buttons_frame = ttk.Frame(parent, padding="20")
        buttons_frame.pack(fill=tk.BOTH, expand=True)
        
        # Buttons
        ttk.Button(buttons_frame, text="Take Quiz", 
                  command=self.take_quiz, width=20).pack(pady=10)
        ttk.Button(buttons_frame, text="View Previous Results", 
                  command=self.view_results, width=20).pack(pady=10)
        ttk.Button(buttons_frame, text="Logout", 
                  command=self.logout, width=20).pack(pady=20)
    
    def clear_window(self):
        for widget in self.parent.winfo_children():
            widget.destroy()
    
    def take_quiz(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM questions ORDER BY RANDOM() LIMIT 5")
        questions = cursor.fetchall()
        conn.close()
        
        if not questions:
            messagebox.showinfo("Info", "No questions available!")
            return
        
        self.quiz_window = tk.Toplevel(self.parent)
        self.quiz_window.title("Take Quiz")
        self.quiz_window.geometry("700x500")
        self.quiz_window.resizable(False, False)
        self.quiz_window.transient(self.parent)
        self.quiz_window.grab_set()
        
        self.quiz_questions = questions
        self.current_question = 0
        self.score = 0
        self.user_answers = []
        
        self.show_question()
    
    def show_question(self):
        for widget in self.quiz_window.winfo_children():
            widget.destroy()
        
        if self.current_question >= len(self.quiz_questions):
            self.finish_quiz()
            return
        
        q = self.quiz_questions[self.current_question]
        
        # Progress
        progress_label = ttk.Label(self.quiz_window, 
                                 text=f"Question {self.current_question + 1} of {len(self.quiz_questions)}", 
                                 font=('Arial', 12, 'bold'))
        progress_label.pack(pady=10)
        
        # Question frame
        question_frame = ttk.Frame(self.quiz_window, padding="20")
        question_frame.pack(fill=tk.BOTH, expand=True)
        
        # Question text
        question_text = tk.Text(question_frame, height=3, width=70, font=('Arial', 11))
        question_text.insert('1.0', q[1])
        question_text.config(state='disabled')
        question_text.pack(pady=10)
        
        # Options
        self.answer_var = tk.StringVar()
        
        options_frame = ttk.Frame(question_frame)
        options_frame.pack(pady=20)
        
        ttk.Radiobutton(options_frame, text=f"A) {q[2]}", variable=self.answer_var, 
                       value="a", width=60).grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Radiobutton(options_frame, text=f"B) {q[3]}", variable=self.answer_var, 
                       value="b", width=60).grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Radiobutton(options_frame, text=f"C) {q[4]}", variable=self.answer_var, 
                       value="c", width=60).grid(row=2, column=0, sticky=tk.W, pady=5)
        ttk.Radiobutton(options_frame, text=f"D) {q[5]}", variable=self.answer_var, 
                       value="d", width=60).grid(row=3, column=0, sticky=tk.W, pady=5)
        
        # Navigation buttons
        nav_frame = ttk.Frame(question_frame)
        nav_frame.pack(pady=20)
        
        if self.current_question == len(self.quiz_questions) - 1:
            ttk.Button(nav_frame, text="Finish Quiz", 
                      command=self.next_question).pack(side=tk.LEFT, padx=5)
        else:
            ttk.Button(nav_frame, text="Next Question", 
                      command=self.next_question).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(nav_frame, text="Cancel Quiz", 
                  command=self.quiz_window.destroy).pack(side=tk.LEFT, padx=5)
    
    def next_question(self):
        if not self.answer_var.get():
            messagebox.showwarning("Warning", "Please select an answer!")
            return
        
        q = self.quiz_questions[self.current_question]
        if self.answer_var.get() == q[6]:
            self.score += 1
        
        self.user_answers.append(self.answer_var.get())
        self.current_question += 1
        self.show_question()
    
    def finish_quiz(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO results (uid, score, total_questions) VALUES (?, ?, ?)", 
                     (self.uid, self.score, len(self.quiz_questions)))
        cursor.execute("UPDATE users SET attempts = attempts + 1 WHERE uid = ?", (self.uid,))
        conn.commit()
        conn.close()
        
        for widget in self.quiz_window.winfo_children():
            widget.destroy()
        
        result_frame = ttk.Frame(self.quiz_window, padding="20")
        result_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(result_frame, text="🎯 QUIZ COMPLETED!", 
                 font=('Arial', 16, 'bold')).pack(pady=10)
        
        ttk.Label(result_frame, text=f"Final Score: {self.score}/{len(self.quiz_questions)}", 
                 font=('Arial', 14)).pack(pady=5)
        
        percentage = (self.score/len(self.quiz_questions))*100
        ttk.Label(result_frame, text=f"Percentage: {percentage:.1f}%", 
                 font=('Arial', 14)).pack(pady=5)
        
        # Show pie chart
        show_pie_chart(result_frame, self.score, len(self.quiz_questions))
        
        ttk.Button(result_frame, text="Close", 
                  command=self.quiz_window.destroy).pack(pady=20)
    
    def view_results(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT timestamp, score, total_questions FROM results WHERE uid=? ORDER BY timestamp DESC", (self.uid,))
        results = cursor.fetchall()
        conn.close()
        
        if not results:
            messagebox.showinfo("Info", "No quiz attempts found!")
            return
        
        results_window = tk.Toplevel(self.parent)
        results_window.title("Previous Results")
        results_window.geometry("600x400")
        results_window.transient(self.parent)
        
        tree_frame = ttk.Frame(results_window)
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
        
        ttk.Button(tree_frame, text="Close", command=results_window.destroy).pack(pady=10)
    
    def logout(self):
        self.show_main_menu_callback()