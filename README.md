# 🧩 Data Fuse: SQL to Excel

**Data Fuse** is a simple yet powerful desktop application that allows users to connect to **MSSQL** or **MySQL** databases, execute SQL queries, and export the results to an **Excel file** — all through an easy-to-use graphical interface.

Built with:
- `Python`
- `customtkinter` (modern GUI)
- `pandas`
- `pyodbc` and `mysql-connector-python`
<img width="1123" height="895" alt="DataFuseSQLtoEXCEL" src="https://github.com/user-attachments/assets/39b7f341-e761-4ac9-9f9c-7692758391e9" />

---

## 🚀 Features

- Connect to **MSSQL** (with or without Windows Authentication) or **MySQL**
- Execute any SQL `SELECT` query
- Export query results to **Excel (.xlsx)**
- Clean and modern dark-themed interface
- “Made by Yogi Mangam” footer with LinkedIn link

---

## 🛠️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/SQLReportCreator.git
cd SQLReportCreator
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app:
```bash
python main.py
```

### 📦 Build Your Own Executable =

If you’d like to create your own `.exe` instead of using the prebuilt one already included:

```bash
pyinstaller --onefile --noconsole main.py
```
📂 After running, you’ll see:
```bash
dist/
 └── main.exe

```
⚙️ Note:
This repo already includes a built version (main.exe, ~47 MB) inside the dist/ folder —
so you can directly launch the app without rebuilding.
