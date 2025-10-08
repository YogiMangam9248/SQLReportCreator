import os
import customtkinter as ctk
from tkinter import messagebox, filedialog
import pandas as pd
import pyodbc
import mysql.connector

# ---------- App Configuration ----------
ctk.set_appearance_mode("dark")  # dark / light
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Multi-DB SQL → Excel Generator")
app.geometry("900x700")


# ---------- Functions ----------
def toggle_auth_fields():
    """Enable or disable username/password fields based on Windows Auth checkbox."""
    if windows_auth_var.get():
        user_entry.configure(state="disabled")
        password_entry.configure(state="disabled")
    else:
        user_entry.configure(state="normal")
        password_entry.configure(state="normal")


def run_query():
    """Run the SQL query on the selected database and export results to Excel."""
    db_type = db_type_var.get()
    server = server_entry.get().strip()
    database = db_entry.get().strip()
    user = user_entry.get().strip()
    password = password_entry.get().strip()
    query = query_textbox.get("1.0", "end-1c").strip()

    if not query:
        messagebox.showerror("Error", "Query cannot be empty.")
        return

    try:
        # ---------- Connect to Database ----------
        if db_type == "MSSQL":
            driver = "ODBC Driver 18 for SQL Server"
            if windows_auth_var.get():  # Windows Authentication
                conn_str = (
                    f"DRIVER={{{driver}}};SERVER={server};DATABASE={database};"
                    f"Trusted_Connection=yes;Encrypt=yes;TrustServerCertificate=yes;"
                )
            else:  # SQL Server Authentication
                conn_str = (
                    f"DRIVER={{{driver}}};SERVER={server};DATABASE={database};"
                    f"UID={user};PWD={password};Encrypt=yes;TrustServerCertificate=yes;"
                )
            conn = pyodbc.connect(conn_str)
            cursor = conn.cursor()
            cursor.execute(query)

            # ---------- Manual safe fetch ----------
            columns = [col[0] for col in cursor.description]
            rows = []
            for row in cursor.fetchall():
                safe_row = []
                for val in row:
                    try:
                        safe_row.append(str(val) if val is not None else None)
                    except Exception:
                        safe_row.append(None)
                rows.append(safe_row)
            df = pd.DataFrame(rows, columns=columns)
            cursor.close()
            conn.close()

        elif db_type == "MySQL":
            conn = mysql.connector.connect(
                host=server, database=database, user=user, password=password
            )
            cursor = conn.cursor()
            cursor.execute(query)
            columns = [col[0] for col in cursor.description]
            rows = []
            for row in cursor.fetchall():
                safe_row = []
                for val in row:
                    safe_row.append(str(val) if val is not None else None)
                rows.append(safe_row)
            df = pd.DataFrame(rows, columns=columns)
            cursor.close()
            conn.close()

        else:
            messagebox.showerror("Error", "Unsupported database type")
            return

        # ---------- Save Excel File ----------
        os.makedirs("reports", exist_ok=True)
        file_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            initialdir=os.path.abspath("reports"),
            title="Save Excel Report",
            filetypes=[("Excel files", "*.xlsx")],
        )
        if file_path:
            df.to_excel(file_path, index=False)
            messagebox.showinfo("Success", f"Report saved at:\n{file_path}")

    except Exception as exc:
        messagebox.showerror("Database Error", str(exc))


# ---------- UI Components ----------
title_label = ctk.CTkLabel(
    app, text="Multi-DB SQL → Excel Generator", font=("Segoe UI", 22, "bold")
)
title_label.pack(pady=20)

frame = ctk.CTkFrame(app)
frame.pack(padx=20, pady=10, fill="both", expand=True)

# Database Type Dropdown
ctk.CTkLabel(frame, text="Database Type:").grid(
    row=0, column=0, sticky="w", padx=10, pady=10
)
db_type_var = ctk.StringVar(value="MSSQL")
db_type_menu = ctk.CTkOptionMenu(
    frame,
    values=["MSSQL", "MySQL"],
    variable=db_type_var,
)
db_type_menu.grid(row=0, column=1, padx=10, pady=10)

# Server / Host
ctk.CTkLabel(frame, text="Server / Host:").grid(
    row=1, column=0, sticky="w", padx=10, pady=10
)
server_entry = ctk.CTkEntry(frame, width=300)
server_entry.grid(row=1, column=1, padx=10, pady=10)

# Database Name
ctk.CTkLabel(frame, text="Database Name:").grid(
    row=2, column=0, sticky="w", padx=10, pady=10
)
db_entry = ctk.CTkEntry(frame, width=300)
db_entry.grid(row=2, column=1, padx=10, pady=10)

# User
ctk.CTkLabel(frame, text="User:").grid(
    row=3, column=0, sticky="w", padx=10, pady=10
)
user_entry = ctk.CTkEntry(frame, width=300)
user_entry.grid(row=3, column=1, padx=10, pady=10)

# Password
ctk.CTkLabel(frame, text="Password:").grid(
    row=4, column=0, sticky="w", padx=10, pady=10
)
password_entry = ctk.CTkEntry(frame, width=300, show="*")
password_entry.grid(row=4, column=1, padx=10, pady=10)

# Windows Authentication Checkbox
windows_auth_var = ctk.BooleanVar(value=True)
windows_auth_checkbox = ctk.CTkCheckBox(
    frame,
    text="Use Windows Authentication",
    variable=windows_auth_var,
    command=toggle_auth_fields,
)
windows_auth_checkbox.grid(row=5, column=1, sticky="w", padx=10, pady=10)

# SQL Query
ctk.CTkLabel(frame, text="SQL Query:").grid(
    row=6, column=0, sticky="nw", padx=10, pady=10
)
query_textbox = ctk.CTkTextbox(frame, width=500, height=200)
query_textbox.grid(row=6, column=1, padx=10, pady=10)

# Run Button (Directly below SQL Query)
run_button = ctk.CTkButton(
    frame, text="Run Query & Export to Excel", command=run_query
)
run_button.grid(row=7, column=1, pady=20, sticky="w")

# Initialize authentication fields state
toggle_auth_fields()

app.mainloop()
