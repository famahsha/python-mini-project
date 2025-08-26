import pandas as pd
import csv
import os
from datetime import datetime

employee_list=[]
with open("employee.csv",'r') as file:
    row=csv.DictReader(file)
    for i in row:
        clear_row={"id":i["ID"].strip().lower(),"name":i["Name"].strip().lower(),
                   "department":i["Department"].strip().lower()}
        employee_list.append(clear_row)
    print(employee_list)
user_id=input("enter id :").strip().lower()
user_name=input("Please enter your name :").strip().lower()
user_dept=input("Enter the department :").strip().lower()
match = False
for emp in employee_list:
    if emp["id"] == user_id and emp["name"] == user_name and  emp["department"] == user_dept:
        print("Name is matched")
        match=True
        current=datetime.now()
        date=current.strftime("%d-%m-%y")
        time=current.strftime("%H:%M:%S")
        print(f"attendence for {user_name} marked successfully on {date}{time}n")
        with open("attendance.csv","a") as f:
            writer=csv.writer(f)
            writer.writerow([user_id,user_name,user_dept,date,time])
        break
if not match:
    print("PLease enter the right input")



# names=['fathima','Haya','Gauri']
# name = input("Please enter your name :")
# alpha= 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ '
# if len(name) != 0:
#     valid = True
#     for i in name:
#         if i not in alpha:
#             valid = False
#     if valid == False:
#             print("Enter a valid name :")
#     if name in names:
#         now=datetime.now()
#         time=now.strftime("%D-%M-%Y %H:%M:%S")
#         with open("attendance.csv","a") as file:
#             file.write(f"{name} present on {time}\n")
#         print("attendance marked successfully ")
#     else:
#         print("Enter a proper name as per the list")
# else:
#     print("please enter an input")

