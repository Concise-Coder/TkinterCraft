import tkinter as tk

THEMES = {
    "light": {
        "bg": "#f0f0f0", "card": "#ffffff", "fg": "#1e1e1e",
        "btn": "#0078d4", "btn_fg": "#ffffff", "sub": "#555555",
    },
    "dark": {
        "bg": "#121212", "card": "#1e1e1e", "fg": "#f5f5f5",
        "btn": "#3b82f6", "btn_fg": "#ffffff", "sub": "#a1a1aa",
    },
}

mode = "light"

def toggle_theme():
    global mode
    mode = "dark" if mode == "light" else "light"
    t = THEMES[mode]
    root.config(bg=t["bg"])
    card.config(bg=t["card"])
    title.config(bg=t["card"], fg=t["fg"])
    status.config(bg=t["card"], fg=t["sub"], text=f"Current Mode: {mode.upper()}")
    toggle_btn.config(
        bg=t["btn"], fg=t["btn_fg"],
        activebackground=t["btn"], activeforeground=t["btn_fg"],
        text="Switch to Light Mode" if mode == "dark" else "Switch to Dark Mode",
    )

root = tk.Tk()
root.title("Modern Tkinter")
root.geometry("420x320")
root.resizable(False, False)

card = tk.Frame(root, padx=30, pady=30)
card.place(relx=0.5, rely=0.5, anchor="center")

title = tk.Label(card, text="Dark Mode Demo", font=("Segoe UI", 22, "bold"))
title.pack(pady=(0, 8))

status = tk.Label(card, font=("Segoe UI", 13))
status.pack(pady=(0, 22))

toggle_btn = tk.Button(
    card, font=("Segoe UI", 14, "bold"), bd=0,
    padx=20, pady=10, cursor="hand2", command=toggle_theme,
)
toggle_btn.pack()

toggle_theme()
mode = "light"
root.mainloop()
