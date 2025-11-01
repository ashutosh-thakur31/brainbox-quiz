import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import ttk

def show_pie_chart(parent, score, total):
    """
    Display a pie chart showing quiz results in a Tkinter window
    
    Args:
        parent: The parent tkinter widget
        score: Number of correct answers
        total: Total number of questions
    """
    wrong = total - score
    labels = ['Correct', 'Wrong']
    sizes = [score, wrong]
    colors = ['#4CAF50', '#F44336']  # Green for correct, Red for wrong
    
    try:
        # Create matplotlib figure
        fig, ax = plt.subplots(figsize=(5, 4))
        
        # Create pie chart
        wedges, texts, autotexts = ax.pie(
            sizes, 
            labels=labels, 
            colors=colors, 
            autopct='%1.1f%%', 
            startangle=90,
            textprops={'fontsize': 10}
        )
        
        # Style the percentage text
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        # Equal aspect ratio ensures the pie is drawn as a circle
        ax.axis('equal')
        
        # Set title
        ax.set_title('Quiz Results', fontsize=12, fontweight='bold', pad=20)
        
        # Add legend
        ax.legend(wedges, labels, title="Results", loc="center left", bbox_to_anchor=(1, 0, 0.5, 1))
        
        # Adjust layout to prevent cutting off
        plt.tight_layout()
        
        # Embed the plot in tkinter window
        canvas = FigureCanvasTkAgg(fig, parent)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=10)
        
        # Add text summary
        summary_text = f"Score: {score}/{total} ({((score/total)*100):.1f}%)"
        summary_label = ttk.Label(parent, text=summary_text, font=('Arial', 11, 'bold'))
        summary_label.pack(pady=5)
        
    except ImportError:
        # Fallback if matplotlib is not available
        show_text_results(parent, score, total)
    except Exception as e:
        # Fallback in case of any error
        print(f"Error displaying chart: {e}")
        show_text_results(parent, score, total)

def show_text_results(parent, score, total):
    """
    Fallback function to display results as text if chart fails
    """
    wrong = total - score
    percentage = (score / total) * 100
    
    result_frame = ttk.Frame(parent)
    result_frame.pack(pady=10)
    
    # Correct answers
    correct_label = ttk.Label(
        result_frame, 
        text=f"✅ Correct: {score}", 
        foreground="green",
        font=('Arial', 11, 'bold')
    )
    correct_label.grid(row=0, column=0, padx=10, pady=5)
    
    # Wrong answers
    wrong_label = ttk.Label(
        result_frame, 
        text=f"❌ Wrong: {wrong}", 
        foreground="red",
        font=('Arial', 11, 'bold')
    )
    wrong_label.grid(row=0, column=1, padx=10, pady=5)
    
    # Percentage
    percentage_label = ttk.Label(
        result_frame, 
        text=f"📊 Percentage: {percentage:.1f}%", 
        font=('Arial', 12, 'bold')
    )
    percentage_label.grid(row=1, column=0, columnspan=2, pady=10)

def create_styled_button(parent, text, command, style="primary"):
    """
    Create a styled button with consistent appearance
    
    Args:
        parent: Parent widget
        text: Button text
        command: Button command
        style: Button style ('primary', 'secondary', 'danger')
    """
    styles = {
        "primary": {"background": "#007bff", "foreground": "white"},
        "secondary": {"background": "#6c757d", "foreground": "white"},
        "danger": {"background": "#dc3545", "foreground": "white"},
        "success": {"background": "#28a745", "foreground": "white"}
    }
    
    btn_style = styles.get(style, styles["primary"])
    
    button = tk.Button(
        parent,
        text=text,
        command=command,
        bg=btn_style["background"],
        fg=btn_style["foreground"],
        font=('Arial', 10),
        relief='flat',
        padx=20,
        pady=10,
        cursor='hand2'
    )
    
    # Add hover effect
    def on_enter(e):
        button['background'] = darken_color(btn_style["background"])
    
    def on_leave(e):
        button['background'] = btn_style["background"]
    
    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)
    
    return button

def darken_color(hex_color, factor=0.8):
    """
    Darken a hex color by a factor
    """
    hex_color = hex_color.lstrip('#')
    rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    darker_rgb = tuple(int(c * factor) for c in rgb)
    return f'#{darker_rgb[0]:02x}{darker_rgb[1]:02x}{darker_rgb[2]:02x}'

def center_window(window):
    """
    Center a tkinter window on screen
    """
    window.update_idletasks()
    width = window.winfo_width()
    height = window.winfo_height()
    x = (window.winfo_screenwidth() // 2) - (width // 2)
    y = (window.winfo_screenheight() // 2) - (height // 2)
    window.geometry(f'{width}x{height}+{x}+{y}')

def validate_mobile_number(mobile):
    """
    Validate mobile number format
    """
    if not mobile:
        return False
    if not mobile.isdigit():
        return False
    if len(mobile) != 10:
        return False
    return True

def validate_uid(uid):
    """
    Validate UID format
    """
    if not uid:
        return False
    if len(uid) < 3:
        return False
    # Add more validation rules as needed
    return True

def get_performance_color(percentage):
    """
    Get color based on performance percentage
    """
    if percentage >= 80:
        return "#28a745"  # Green
    elif percentage >= 60:
        return "#ffc107"  # Yellow
    elif percentage >= 40:
        return "#fd7e14"  # Orange
    else:
        return "#dc3545"  # Red