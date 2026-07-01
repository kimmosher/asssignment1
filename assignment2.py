import csv

#===========================
# Task 2: Read a CSV File
#===========================

def read_employees():
    new_dict = {}
    new_list = []
    try: 
        with open('../csv/employees.csv', 'r') as file:
            reader = csv.reader(file)
            first_time_thru = True
            for row in reader:
                
                if first_time_thru:
                    new_dict["fields"] = row
                    first_time_thru = False
                else:
                    new_list.append(row)
            new_dict["rows"] = new_list
            print(f"Employees: {new_dict}")
            return new_dict
    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")        

employees=read_employees()  
print(employees)          
#=================================
# Task 3: Find the Column Index       
#=================================
def column_index(employee_id):
    return employees["fields"].index(employee_id) 
   
employee_id_column = column_index("employee_id")
#========================================
# Task 4: Find the Employee First Name       
#========================================
def first_name(row_number):
    col_index = column_index("first_name")
    return employees["rows"][row_number][col_index]
#=======================================================
# Task 5: Find the Employee: a Function  in a Function    
#=======================================================

def employee_find(employee_id):
    def employee_match(row):
        return int(row[employee_id_column]) == employee_id
    matches = list(filter(employee_match, employees["rows"]))
    return matches
#==========================================
# Task 6: Find the Employee with a Lambda
#==========================================

def employee_find_2(employee_id):
    matches = list(filter(lambda row: int(row[employee_id_column]) == employee_id, employees["rows"]))
    return matches  
#===================================================
# Task 7: Sort the Rows by last_name Using a Lambda
#===================================================
def sort_by_last_name():
    last_name_index = column_index("last_name")
    employees["rows"].sort(key=lambda row: row[last_name_index])
    return employees["rows"]
#=========================================
# Task 8: create a dict for an employee
#=========================================
def employee_dict(employee_row):
    employee_dict = {}
    for i in range(len(employees["fields"])):
        if employees["fields"][i] != "employee_id":
            employee_dict[employees["fields"][i]] = employee_row[i]
    return employee_dict

employee_dict("last_name")
#=============================================
# Task 9: A dict of dicts, for all Employees
#============================================
def all_employees_dict():
    all_employees_dict = {}
    for row in employees["rows"]:
        employee_id = row[employee_id_column]
        all_employees_dict[employee_id] = employee_dict(row)
    return all_employees_dict

print(all_employees_dict())
#=============================
# Task 10: Use the os Module
# #============================
import os
def get_this_value():
    return os.getenv("THISVALUE")

#===================================
# Task 11: Creating Your Own Module
#===================================
import custom_module
def set_that_secret(new_secret):
    custom_module.set_secret(new_secret) 
     
set_that_secret("TEST")
print(custom_module.secret)

#===============================================
# Task 12: Read Minutes1.csv and Minutes2.csv
#===============================================
def read_minutes():
    def read_csv_file(file_path):
        new_list=[]
        new_list=[]
        new_dict={}
        with open(file_path, 'r') as file:
            reader = csv.reader(file)
            new_dict["fields"] = next(reader)
            new_dict["rows"] = list(reader)
            new_dict["rows"] = [tuple(row) for row in new_dict["rows"]]
            return new_dict
    v1=read_csv_file('../csv/minutes1.csv')
    v2=read_csv_file('../csv/minutes2.csv')
    return v1, v2
minutes1, minutes2 = read_minutes()
print(minutes1)
print(minutes2)

#==============================
# Task 13: Create minutes_set
#==============================
def create_minutes_set():
    v1, v2 = read_minutes()
    minutes_set = set(v1["rows"]) | set(v2["rows"])
    return minutes_set  
minutes_set = create_minutes_set()
#==============================
# Task 13: Convert to datetime
#==============================
from datetime import datetime
def create_minutes_list():  
    minutes_list = []
    minutes_list=list(minutes_set)
    minutes_list= list(map(lambda row: (row[0], datetime.strptime(row[1], "%B %d, %Y")), minutes_list))
    return minutes_list
minutes_list = create_minutes_list()
print(minutes_list)
#================================
# Task 13: Write Out Sorted List
#================================
def write_sorted_list():    
    sorted_list = create_minutes_list()
    sorted_list.sort(key=lambda row: row[1])
    sorted_list=list(map(lambda item: item, (sorted_list)))
    sorted_list = [
        (row[0], row[1].strftime("%B %d, %Y"))
        for row in sorted_list
    ]
    with open('minutes.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Date"])
        for row in sorted_list:            
            writer.writerow(row)
    return sorted_list
    
write_sorted_list()