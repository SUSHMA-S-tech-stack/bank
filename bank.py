import tkinter as tk
from tkinter import messagebox

# ===================== COLORS =====================
BG = "#1e1e1e"
SIDEBAR = "#252526"
CARD = "#2d2d30"
BTN = "#0e639c"
TEXT = "#ffffff"

# ===================== MAIN WINDOW =====================
root = tk.Tk()
root.title("Bank Management System")
root.geometry("900x550")
root.resizable(False, False)
root.configure(bg=BG)

# ===================== LOGIN FUNCTION =====================
def login():
    username = user_entry.get()
    password = pass_entry.get()

    if username == "admin" and password == "1234":
        login_frame.destroy()
        dashboard()
    else:
        messagebox.showerror("Login Failed", "Invalid Username or Password")

# ===================== DASHBOARD =====================
def dashboard():
    # Sidebar
    sidebar = tk.Frame(root, bg=SIDEBAR, width=200)
    sidebar.pack(side="left", fill="y")

    tk.Label(sidebar, text="🏦 MyBank",
             bg=SIDEBAR, fg=TEXT,
             font=("Segoe UI", 18, "bold")).pack(pady=20)

    def menu_btn(text):
        return tk.Button(sidebar, text=text,
                         bg=BTN, fg="white",
                         font=("Segoe UI", 11),
                         relief="flat")

    menu_btn("Create Account").pack(fill="x", padx=15, pady=10)
    menu_btn("Deposit").pack(fill="x", padx=15, pady=10)
    menu_btn("Withdraw").pack(fill="x", padx=15, pady=10)
    menu_btn("Balance Enquiry").pack(fill="x", padx=15, pady=10)
    menu_btn("Customer Details").pack(fill="x", padx=15, pady=10)

    tk.Button(sidebar, text="Logout",
              bg="#a1260d", fg="white",
              font=("Segoe UI", 11),
              relief="flat",
              command=root.destroy).pack(fill="x", padx=15, pady=30)

    # Main Area
    main = tk.Frame(root, bg=BG)
    main.pack(side="right", fill="both", expand=True)

    tk.Label(main, text="Welcome to Bank Management System",
             bg=BG, fg=TEXT,
             font=("Segoe UI", 20, "bold")).pack(pady=30)

    # Cards
    card_frame = tk.Frame(main, bg=BG)
    card_frame.pack()

    def info_card(title, value):
        card = tk.Frame(card_frame, bg=CARD, width=220, height=120)
        card.pack(side="left", padx=20)
        card.pack_propagate(False)

        tk.Label(card, text=title,
                 bg=CARD, fg="#bbbbbb",
                 font=("Segoe UI", 12)).pack(pady=10)

        tk.Label(card, text=value,
                 bg=CARD, fg="white",
                 font=("Segoe UI", 20, "bold")).pack()

    info_card("Total Customers", "125")
    info_card("Total Accounts", "140")
    info_card("Total Balance", "₹5,20,000")

# ===================== LOGIN UI =====================
login_frame = tk.Frame(root, bg=CARD, width=400, height=350)
login_frame.place(relx=0.5, rely=0.5, anchor="center")
login_frame.pack_propagate(False)

tk.Label(login_frame, text="Bank Login",
         bg=CARD, fg=TEXT,
         font=("Segoe UI", 20, "bold")).pack(pady=25)

tk.Label(login_frame, text="Username",
         bg=CARD, fg=TEXT,
         font=("Segoe UI", 11)).pack(anchor="w", padx=40)

user_entry = tk.Entry(login_frame, font=("Segoe UI", 11))
user_entry.pack(padx=40, pady=5, fill="x")

tk.Label(login_frame, text="Password",
         bg=CARD, fg=TEXT,
         font=("Segoe UI", 11)).pack(anchor="w", padx=40, pady=10)

pass_entry = tk.Entry(login_frame, show="*", font=("Segoe UI", 11))
pass_entry.pack(padx=40, pady=5, fill="x")

tk.Button(login_frame, text="Login",
          bg=BTN, fg="white",
          font=("Segoe UI", 12, "bold"),
          relief="flat",
          command=login).pack(pady=30, ipadx=10, ipady=5)

tk.Label(login_frame, text="Username: admin | Password: 1234",
         bg=CARD, fg="#aaaaaa",
         font=("Segoe UI", 9)).pack()

root.mainloop()
