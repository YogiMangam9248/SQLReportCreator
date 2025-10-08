import os
import webbrowser
from typing import Optional

import pandas as pd
import pyodbc
import mysql.connector
from tkinter import messagebox, filedialog


def run_query(
    db_type: str,
    server: str,
    database: str,
    user: str,
    password: str,
    query: str,
    windows_auth: bool,
) -> None:
    """
    Run SQL query on the selected database and export results to Excel.

    Args:
        db_type (str): Type of database ("MSSQL" or "MySQL").
        server (str): Database server or host.
        database (str): Database name.
        user (str): Username (ignored if windows_auth is True).
        password (str): Password (ignored if windows_auth is True).
        query (str): SQL query to execute.
        windows_auth (bool): Whether to use Windows Authentication (MSSQL only).
    """
    if not query:
        messagebox.showerror("Error", "Query cannot be empty.")
        return

    try:
        # ---------- Connect to Database ----------
        if db_type == "MSSQL":
            driver = "ODBC Driver 18 for SQL Server"
            if windows_auth:
                conn_str = (
                    f"DRIVER={{{driver}}};SERVER={server};DATABASE={database};"
                    "Trusted_Connection=yes;Encrypt=yes;TrustServerCertificate=yes;"
                )
            else:
                conn_str = (
                    f"DRIVER={{{driver}}};SERVER={server};DATABASE={database};"
                    f"UID={user};PWD={password};Encrypt=yes;TrustServerCertificate=yes;"
                )
            conn = pyodbc.connect(conn_str)
            cursor = conn.cursor()
            cursor.execute(query)

        elif db_type == "MySQL":
            conn = mysql.connector.connect(
                host=server,
                database=database,
                user=user,
                password=password,
            )
            cursor = conn.cursor()
            cursor.execute(query)

        else:
            messagebox.showerror("Error", "Unsupported database type")
            return

        # ---------- Fetch Data ----------
        columns = [col[0] for col in cursor.description]
        rows = [[str(val) if val is not None else None for val in row] for row in cursor.fetchall()]
        df = pd.DataFrame(rows, columns=columns)

        cursor.close()
        conn.close()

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


def open_linkedin(event: Optional[object] = None) -> None:
    """Open LinkedIn profile in the default web browser."""
    webbrowser.open_new("https://www.linkedin.com/in/yogimangam/")
