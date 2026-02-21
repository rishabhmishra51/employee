import sqlite3
import os
from datetime import datetime

class PayrollDatabase:
    def __init__(self, db_name='payroll.db'):
        self.db_name = db_name
        self.connection = None
        self.init_database()
    
    def init_database(self):
        self.connection = sqlite3.connect(self.db_name)
        cursor = self.connection.cursor()
        
        # Employees Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS employees (
                emp_id INTEGER PRIMARY KEY AUTOINCREMENT,
                emp_name TEXT NOT NULL,
                emp_email TEXT UNIQUE,
                emp_phone TEXT,
                designation TEXT,
                department TEXT,
                base_salary REAL NOT NULL,
                hire_date TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Attendance Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS attendance (
                att_id INTEGER PRIMARY KEY AUTOINCREMENT,
                emp_id INTEGER NOT NULL,
                att_date TEXT NOT NULL,
                status TEXT CHECK(status IN ('Present', 'Absent', 'Leave')),
                FOREIGN KEY (emp_id) REFERENCES employees(emp_id),
                UNIQUE(emp_id, att_date)
            )
        ''')
        
        # Payroll Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS payroll (
                payroll_id INTEGER PRIMARY KEY AUTOINCREMENT,
                emp_id INTEGER NOT NULL,
                month TEXT NOT NULL,
                base_salary REAL,
                working_days INTEGER,
                leaves_taken INTEGER,
                salary_earned REAL,
                deductions REAL,
                net_salary REAL,
                generated_date TEXT,
                FOREIGN KEY (emp_id) REFERENCES employees(emp_id),
                UNIQUE(emp_id, month)
            )
        ''')
        
        self.connection.commit()
    
    def add_employee(self, name, email, phone, designation, department, base_salary):
        cursor = self.connection.cursor()
        try:
            cursor.execute('''
                INSERT INTO employees 
                (emp_name, emp_email, emp_phone, designation, department, base_salary, hire_date)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (name, email, phone, designation, department, base_salary, datetime.now().strftime('%Y-%m-%d')))
            self.connection.commit()
            return True, "Employee added"
        except sqlite3.IntegrityError:
            return False, "Email exists"
        except Exception as e:
            return False, str(e)
    
    def get_all_employees(self):
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM employees')
        return cursor.fetchall()
    
    def get_employee(self, emp_id):
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM employees WHERE emp_id = ?', (emp_id,))
        return cursor.fetchone()
    
    def update_employee(self, emp_id, name, email, phone, designation, department, base_salary):
        cursor = self.connection.cursor()
        try:
            cursor.execute('''
                UPDATE employees 
                SET emp_name=?, emp_email=?, emp_phone=?, designation=?, department=?, base_salary=?
                WHERE emp_id=?
            ''', (name, email, phone, designation, department, base_salary, emp_id))
            self.connection.commit()
            return True, "Employee updated"
        except Exception as e:
            return False, str(e)
    
    def delete_employee(self, emp_id):
        cursor = self.connection.cursor()
        try:
            cursor.execute('DELETE FROM employees WHERE emp_id = ?', (emp_id,))
            self.connection.commit()
            return True, "Employee deleted"
        except Exception as e:
            return False, str(e)
    
    def mark_attendance(self, emp_id, att_date, status):
        cursor = self.connection.cursor()
        try:
            cursor.execute('''
                INSERT OR REPLACE INTO attendance (emp_id, att_date, status)
                VALUES (?, ?, ?)
            ''', (emp_id, att_date, status))
            self.connection.commit()
            return True, "Attendance marked"
        except Exception as e:
            return False, str(e)
    
    def get_attendance(self, emp_id, month):
        cursor = self.connection.cursor()
        cursor.execute('''
            SELECT status FROM attendance 
            WHERE emp_id = ? AND att_date LIKE ?
            ORDER BY att_date
        ''', (emp_id, f'{month}%'))
        return cursor.fetchall()
    
    def add_payroll(self, emp_id, month, base_salary, working_days, leaves_taken, salary_earned, deductions, net_salary):
        cursor = self.connection.cursor()
        try:
            cursor.execute('''
                INSERT OR REPLACE INTO payroll 
                (emp_id, month, base_salary, working_days, leaves_taken, salary_earned, deductions, net_salary, generated_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (emp_id, month, base_salary, working_days, leaves_taken, salary_earned, deductions, net_salary, datetime.now().strftime('%Y-%m-%d')))
            self.connection.commit()
            return True, "Payroll generated"
        except Exception as e:
            return False, str(e)
    
    def get_payroll(self, emp_id, month):
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM payroll WHERE emp_id = ? AND month = ?', (emp_id, month))
        return cursor.fetchone()
    
    def close(self):
        if self.connection:
            self.connection.close()