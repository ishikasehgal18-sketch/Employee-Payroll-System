class Employee:
    def __init__(self, emp_id, name, hourly_rate, tax_rate=0.15):
        self.emp_id = emp_id
        self.name = name
        self.hourly_rate = hourly_rate
        self.tax_rate = tax_rate

    def calculate_payroll(self, hours_worked):
        # Overtime calculation: 1.5x rate for hours > 40
        regular_hours = min(hours_worked, 40)
        overtime_hours = max(0, hours_worked - 40)

        regular_pay = regular_hours * self.hourly_rate
        overtime_pay = overtime_hours * (self.hourly_rate * 1.5)
        
        gross_pay = regular_pay + overtime_pay
        tax_deduction = gross_pay * self.tax_rate
        net_pay = gross_pay - tax_deduction

        return {
            "Gross Pay": round(gross_pay, 2),
            "Tax Deduction": round(tax_deduction, 2),
            "Net Pay": round(net_pay, 2)
        }

class PayrollSystem:
    def __init__(self):
        self.employee_list = []

    def add_employee(self, employee):
        self.employee_list.append(employee)

    def print_payslips(self, hours_dict):
        print("\n--- EMPLOYEE PAYSLIPS ---")
        for emp in self.employee_list:
            hours = hours_dict.get(emp.emp_id, 0)
            pay_details = emp.calculate_payroll(hours)
            
            print(f"Employee ID : {emp.emp_id}")
            print(f"Name        : {emp.name}")
            print(f"Hours Worked: {hours}")
            print(f"Gross Pay   : ${pay_details['Gross Pay']}")
            print(f"Tax ({int(emp.tax_rate * 100)}%): ${pay_details['Tax Deduction']}")
            print(f"Net Pay     : ${pay_details['Net Pay']}")
            print("-" * 25)

# --- Example Usage ---
if __name__ == "__main__":
    system = PayrollSystem()

    # Create Employees
    emp1 = Employee("001", "Alice Smith", 25.0)
    emp2 = Employee("002", "Bob Johnson", 20.0, tax_rate=0.20)

    # Add to System
    system.add_employee(emp1)
    system.add_employee(emp2)

    # Process Payroll (Hours worked for the pay period)
    hours_worked = {
        "001": 45,  # Worked 45 hours (with overtime)
        "002": 40   # Worked 40 hours
    }

    system.print_payslips(hours_worked)
