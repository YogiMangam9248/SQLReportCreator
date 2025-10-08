import customtkinter as ctk
from tkinter import BooleanVar, StringVar
from conn.queries import run_query, open_linkedin

# ---------- App Configuration ----------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

app = ctk.CTk()
app.title("Data Fuse : SQL to Excel")
app.geometry("900x700")


# ---------- GUI Functions ----------
def toggle_auth_fields() -> None:
    """Enable or disable username/password fields based on Windows Auth checkbox."""
    if windows_auth_var.get():
        user_entry.configure(state="disabled")
        password_entry.configure(state="disabled")
    else:
        user_entry.configure(state="normal")
        password_entry.configure(state="normal")


def on_run_query() -> None:
    """Trigger run_query function with values from GUI fields."""
    run_query(
        db_type=db_type_var.get(),
        server=server_entry.get().strip(),
        database=db_entry.get().strip(),
        user=user_entry.get().strip(),
        password=password_entry.get().strip(),
        query=query_textbox.get("1.0", "end-1c").strip(),
        windows_auth=windows_auth_var.get(),
    )


# ---------- UI Components ----------
title_label = ctk.CTkLabel(
    app,
    text="Data Fuse : SQL to Excel",
    font=("Segoe UI", 22, "bold")
)
title_label.pack(pady=20)

frame = ctk.CTkFrame(app)
frame.pack(padx=20, pady=10, fill="both", expand=True)

db_type_var = StringVar(value="MSSQL")
ctk.CTkLabel(frame, text="Database Type:").grid(
    row=0, column=0, sticky="w", padx=10, pady=10
)
db_type_menu = ctk.CTkOptionMenu(
    frame,
    values=["MSSQL", "MySQL"],
    variable=db_type_var
)
db_type_menu.grid(row=0, column=1, padx=10, pady=10)

ctk.CTkLabel(frame, text="Server / Host:").grid(
    row=1, column=0, sticky="w", padx=10, pady=10
)
server_entry = ctk.CTkEntry(frame, width=300)
server_entry.grid(row=1, column=1, padx=10, pady=10)

ctk.CTkLabel(frame, text="Database Name:").grid(
    row=2, column=0, sticky="w", padx=10, pady=10
)
db_entry = ctk.CTkEntry(frame, width=300)
db_entry.grid(row=2, column=1, padx=10, pady=10)

ctk.CTkLabel(frame, text="User:").grid(
    row=3, column=0, sticky="w", padx=10, pady=10
)
user_entry = ctk.CTkEntry(frame, width=300)
user_entry.grid(row=3, column=1, padx=10, pady=10)

ctk.CTkLabel(frame, text="Password:").grid(
    row=4, column=0, sticky="w", padx=10, pady=10
)
password_entry = ctk.CTkEntry(frame, width=300, show="*")
password_entry.grid(row=4, column=1, padx=10, pady=10)

windows_auth_var = BooleanVar(value=True)
windows_auth_checkbox = ctk.CTkCheckBox(
    frame,
    text="Use Windows Authentication",
    variable=windows_auth_var,
    command=toggle_auth_fields
)
windows_auth_checkbox.grid(row=5, column=1, sticky="w", padx=10, pady=10)

ctk.CTkLabel(frame, text="SQL Query:").grid(
    row=6, column=0, sticky="nw", padx=10, pady=10
)
query_textbox = ctk.CTkTextbox(frame, width=500, height=200)
query_textbox.grid(row=6, column=1, padx=10, pady=10)

run_button = ctk.CTkButton(
    frame,
    text="Run Query & Export to Excel",
    command=on_run_query
)
run_button.grid(row=7, column=1, pady=20, sticky="w")

# ---------- Footer Box ----------
footer_frame = ctk.CTkFrame(app, fg_color="#1f1f1f", corner_radius=10)
footer_frame.pack(side="bottom", pady=10)

footer_label = ctk.CTkLabel(
    footer_frame,
    text="Made by Yogi Mangam",
    fg_color=None,
    cursor="hand2",
    font=("Segoe UI", 10, "bold"),
    padx=10,
    pady=5
)
footer_label.pack()
footer_label.bind("<Button-1>", open_linkedin)

# ---------- Initialize ----------
toggle_auth_fields()
app.mainloop()
