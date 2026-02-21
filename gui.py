import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from database import PayrollDatabase
from payslip_generator import PayslipGenerator

class PayrollApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Employee Payroll System")
        self.root.geometry("1000x700")
        self.db = PayrollDatabase()
        self.payslip_gen = PayslipGenerator()
        
        self.create_menu()
        self.create_tabs()
    
    def create_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Exit", command=self.root.quit)
    
    def create_tabs(self):
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.employee_tab = ttk.Frame(notebook)
        self.attendance_tab = ttk.Frame(notebook)
        self.payroll_tab = ttk.Frame(notebook)
        self.reports_tab = ttk.Frame(notebook)
        
        notebook.add(self.employee_tab, text='Employees')
        notebook.add(self.attendance_tab, text='Attendance')
        notebook.add(self.payroll_tab, text='Payroll')
        notebook.add(self.reports_tab, text='Reports')
        
        self.create_employee_tab()
        self.create_attendance_tab()
        self.create_payroll_tab()
        self.create_reports_tab()
    
    def create_employee_tab(self):
        input_frame = ttk.LabelFrame(self.employee_tab, text="Add/Edit Employee", padding=10)
        input_frame.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(input_frame, text="Name:").grid(row=0, column=0, sticky='w')
        self.emp_name = ttk.Entry(input_frame, width=30)
        self.emp_name.grid(row=0, column=1, sticky='ew')
        
        ttk.Label(input_frame, text="Email:").grid(row=1, column=0, sticky='w')
        self.emp_email = ttk.Entry(input_frame, width=30)
        self.emp_email.grid(row=1, column=1, sticky='ew')
        
        ttk.Label(input_frame, text="Phone:").grid(row=2, column=0, sticky='w')
        self.emp_phone = ttk.Entry(input_frame, width=30)
        self.emp_phone.grid(row=2, column=1, sticky='ew')
        
        ttk.Label(input_frame, text="Designation:").grid(row=3, column=0, sticky='w')
        self.emp_designation = ttk.Entry(input_frame, width=30)
        self.emp_designation.grid(row=3, column=1, sticky='ew')
        
        ttk.Label(input_frame, text="Department:").grid(row=4, column=0, sticky='w')
        self.emp_department = ttk.Entry(input_frame, width=30)
        self.emp_department.grid(row=4, column=1, sticky='ew')
        
        ttk.Label(input_frame, text="Base Salary:").grid(row=5, column=0, sticky='w')
        self.emp_salary = ttk.Entry(input_frame, width=30)
        self.emp_salary.grid(row=5, column=1, sticky='ew')
        
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=6, column=0, columnspan=2, pady=10)
        
        ttk.Button(button_frame, text="Add Employee", command=self.add_employee).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Update", command=self.update_employee).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Delete", command=self.delete_employee).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Clear", command=self.clear_employee_fields).pack(side='left', padx=5)
        
        # Employee List
        list_frame = ttk.LabelFrame(self.employee_tab, text="Employee List", padding=10)
        list_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.emp_tree = ttk.Treeview(list_frame, columns=('ID', 'Name', 'Email', 'Designation', 'Salary'), height=15)
        self.emp_tree.column('#0', width=0, stretch='no')
        self.emp_tree.column('ID', width=50)
        self.emp_tree.column('Name', width=120)
        self.emp_tree.column('Email', width=150)
        self.emp_tree.column('Designation', width=100)
        self.emp_tree.column('Salary', width=100)
        
        self.emp_tree.heading('#0', text='')
        self.emp_tree.heading('ID', text='ID')
        self.emp_tree.heading('Name', text='Name')
        self.emp_tree.heading('Email', text='Email')
        self.emp_tree.heading('Designation', text='Designation')
        self.emp_tree.heading('Salary', text='Salary')
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.emp_tree.yview)
        self.emp_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side='right', fill='y')
        self.emp_tree.pack(fill='both', expand=True)
        
        self.emp_tree.bind('<<TreeviewSelect>>', self.select_employee)
        
        self.refresh_employee_list()
    
    def refresh_employee_list(self):
        self.emp_tree.delete(*self.emp_tree.get_children())
        employees = self.db.get_all_employees()
        for emp in employees:
            self.emp_tree.insert('', 'end', values=(emp[0], emp[1], emp[2], emp[4], f"${emp[6]:.2f}"))
    
    def select_employee(self, event):
        selection = self.emp_tree.selection()
        if selection:
            item = self.emp_tree.item(selection[0])
            emp_id = item['values'][0]
            emp = self.db.get_employee(emp_id)
            if emp:
                self.emp_name.delete(0, 'end')
                self.emp_name.insert(0, emp[1])
                self.emp_email.delete(0, 'end')
                self.emp_email.insert(0, emp[2])
                self.emp_phone.delete(0, 'end')
                self.emp_phone.insert(0, emp[3])
                self.emp_designation.delete(0, 'end')
                self.emp_designation.insert(0, emp[4])
                self.emp_department.delete(0, 'end')
                self.emp_department.insert(0, emp[5])
                self.emp_salary.delete(0, 'end')
                self.emp_salary.insert(0, emp[6])
                self.selected_emp_id = emp_id
    
    def add_employee(self):
        try:
            name = self.emp_name.get()
            email = self.emp_email.get()
            phone = self.emp_phone.get()
            designation = self.emp_designation.get()
            department = self.emp_department.get()
            salary = float(self.emp_salary.get())
            
            if not all([name, email, phone, designation, department]):
                messagebox.showerror("Error", "All fields required")
                return
            
            success, msg = self.db.add_employee(name, email, phone, designation, department, salary)
            if success:
                messagebox.showinfo("Success", msg)
                self.clear_employee_fields()
                self.refresh_employee_list()
            else:
                messagebox.showerror("Error", msg)
        except ValueError:
            messagebox.showerror("Error", "Invalid salary")
    
    def update_employee(self):
        try:
            if not hasattr(self, 'selected_emp_id'):
                messagebox.showerror("Error", "Select employee first")
                return
            
            name = self.emp_name.get()
            email = self.emp_email.get()
            phone = self.emp_phone.get()
            designation = self.emp_designation.get()
            department = self.emp_department.get()
            salary = float(self.emp_salary.get())
            
            success, msg = self.db.update_employee(self.selected_emp_id, name, email, phone, designation, department, salary)
            if success:
                messagebox.showinfo("Success", msg)
                self.refresh_employee_list()
            else:
                messagebox.showerror("Error", msg)
        except ValueError:
            messagebox.showerror("Error", "Invalid salary")
    
    def delete_employee(self):
        if not hasattr(self, 'selected_emp_id'):
            messagebox.showerror("Error", "Select employee first")
            return
        
        if messagebox.askyesno("Confirm", "Delete this employee?"):
            success, msg = self.db.delete_employee(self.selected_emp_id)
            if success:
                messagebox.showinfo("Success", msg)
                self.clear_employee_fields()
                self.refresh_employee_list()
            else:
                messagebox.showerror("Error", msg)
    
    def clear_employee_fields(self):
        self.emp_name.delete(0, 'end')
        self.emp_email.delete(0, 'end')
        self.emp_phone.delete(0, 'end')
        self.emp_designation.delete(0, 'end')
        self.emp_department.delete(0, 'end')
        self.emp_salary.delete(0, 'end')
    
    def create_attendance_tab(self):
        input_frame = ttk.LabelFrame(self.attendance_tab, text="Mark Attendance", padding=10)
        input_frame.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(input_frame, text="Employee:").grid(row=0, column=0, sticky='w')
        self.att_emp = ttk.Combobox(input_frame, width=27)
        self.att_emp.grid(row=0, column=1, sticky='ew')
        
        ttk.Label(input_frame, text="Date (YYYY-MM-DD):").grid(row=1, column=0, sticky='w')
        self.att_date = ttk.Entry(input_frame, width=30)
        self.att_date.grid(row=1, column=1, sticky='ew')
        self.att_date.insert(0, datetime.now().strftime('%Y-%m-%d'))
        
        ttk.Label(input_frame, text="Status:").grid(row=2, column=0, sticky='w')
        self.att_status = ttk.Combobox(input_frame, values=['Present', 'Absent', 'Leave'], width=27)
        self.att_status.grid(row=2, column=1, sticky='ew')
        self.att_status.set('Present')
        
        ttk.Button(input_frame, text="Mark Attendance", command=self.mark_attendance).grid(row=3, column=0, columnspan=2, pady=10)
        
        self.refresh_employees_combo()
    
    def refresh_employees_combo(self):
        employees = self.db.get_all_employees()
        emp_list = [f"{e[0]} - {e[1]}" for e in employees]
        self.att_emp['values'] = emp_list
    
    def mark_attendance(self):
        try:
            emp_data = self.att_emp.get().split(' - ')
            emp_id = int(emp_data[0])
            att_date = self.att_date.get()
            status = self.att_status.get()
            
            success, msg = self.db.mark_attendance(emp_id, att_date, status)
            if success:
                messagebox.showinfo("Success", msg)
            else:
                messagebox.showerror("Error", msg)
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def create_payroll_tab(self):
        input_frame = ttk.LabelFrame(self.payroll_tab, text="Generate Payroll", padding=10)
        input_frame.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(input_frame, text="Employee:").grid(row=0, column=0, sticky='w')
        self.payroll_emp = ttk.Combobox(input_frame, width=27)
        self.payroll_emp.grid(row=0, column=1, sticky='ew')
        
        ttk.Label(input_frame, text="Month (YYYY-MM):").grid(row=1, column=0, sticky='w')
        self.payroll_month = ttk.Entry(input_frame, width=30)
        self.payroll_month.grid(row=1, column=1, sticky='ew')
        self.payroll_month.insert(0, datetime.now().strftime('%Y-%m'))
        
        ttk.Label(input_frame, text="Working Days:").grid(row=2, column=0, sticky='w')
        self.payroll_days = ttk.Entry(input_frame, width=30)
        self.payroll_days.grid(row=2, column=1, sticky='ew')
        self.payroll_days.insert(0, '20')
        
        ttk.Label(input_frame, text="Leaves Taken:").grid(row=3, column=0, sticky='w')
        self.payroll_leaves = ttk.Entry(input_frame, width=30)
        self.payroll_leaves.grid(row=3, column=1, sticky='ew')
        self.payroll_leaves.insert(0, '0')
        
        ttk.Button(input_frame, text="Generate Payroll & Payslip", command=self.generate_payroll).grid(row=4, column=0, columnspan=2, pady=10)
        
        self.refresh_payroll_combo()
    
    def refresh_payroll_combo(self):
        employees = self.db.get_all_employees()
        emp_list = [f"{e[0]} - {e[1]}" for e in employees]
        self.payroll_emp['values'] = emp_list
    
    def generate_payroll(self):
        try:
            emp_data = self.payroll_emp.get().split(' - ')
            emp_id = int(emp_data[0])
            month = self.payroll_month.get()
            working_days = int(self.payroll_days.get())
            leaves_taken = int(self.payroll_leaves.get())
            
            emp = self.db.get_employee(emp_id)
            base_salary = emp[6]
            
            salary_earned = (base_salary / working_days) * (working_days - leaves_taken)
            deductions = salary_earned * 0.1
            net_salary = salary_earned - deductions
            
            success, msg = self.db.add_payroll(emp_id, month, base_salary, working_days, leaves_taken, salary_earned, deductions, net_salary)
            
            if success:
                payroll = self.db.get_payroll(emp_id, month)
                self.payslip_gen.generate_payslip(emp, payroll)
                messagebox.showinfo("Success", f"Payroll generated!\nNet Salary: ${net_salary:.2f}")
            else:
                messagebox.showerror("Error", msg)
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def create_reports_tab(self):
        ttk.Label(self.reports_tab, text="Reports & Analytics", font=('Arial', 14)).pack(pady=20)
        
        btn_frame = ttk.Frame(self.reports_tab)
        btn_frame.pack(pady=20)
        
        ttk.Button(btn_frame, text="Total Employees", command=self.show_total_employees).pack(pady=5)
        ttk.Button(btn_frame, text="Salary Summary", command=self.show_salary_summary).pack(pady=5)
        ttk.Button(btn_frame, text="Department-wise Salary", command=self.show_dept_summary).pack(pady=5)
    
    def show_total_employees(self):
        employees = self.db.get_all_employees()
        messagebox.showinfo("Total Employees", f"Total: {len(employees)} employees")
    
    def show_salary_summary(self):
        employees = self.db.get_all_employees()
        total_salary = sum([e[6] for e in employees])
        avg_salary = total_salary / len(employees) if employees else 0
        messagebox.showinfo("Salary Summary", f"Total: ${total_salary:.2f}\nAverage: ${avg_salary:.2f}")
    
    def show_dept_summary(self):
        employees = self.db.get_all_employees()
        dept_data = {}
        for emp in employees:
            dept = emp[5]
            if dept not in dept_data:
                dept_data[dept] = 0
            dept_data[dept] += emp[6]
        
        msg = "Department-wise Salary:\n\n"
        for dept, salary in dept_data.items():
            msg += f"{dept}: ${salary:.2f}\n"
        messagebox.showinfo("Department Summary", msg)

if __name__ == '__main__':
    root = tk.Tk()
    app = PayrollApp(root)
    root.mainloop()