from site import USER_BASE

import pandas as pd
import numpy as np
import csv
import os
from datetime import datetime
import streamlit as st
#--------------------Functions-----------------------------------
def create_employee_file():
    employees={'id':[101,102,103,104,105,106,107,108,109,110],
               'name':['Arun','Sachin','shreya','Vikram','Rohit','john', 'aisha', 'meera', 'vikram', 'anita'],
               'department':['IT','HR','Sales','Marketing','Admin','Operations', 'Customer Service','IT', 'Finance', 'Marketing']
               }
    df_employees=pd.DataFrame(employees)
    if not os.path.exists("employees.csv"):
        df_employees.to_csv("employees.csv",index=False)
#-------
def check_user_data(user_id,user_name,user_department):
    df_attend=pd.read_csv("employees.csv")
    df_attend['id']=df_attend['id'].astype(str).str.strip()
    df_attend['name']=df_attend['name'].str.strip().str.lower()
    df_attend['department']=df_attend['department'].str.strip().str.lower()

    check_match=df_attend[(df_attend['id']==user_id) & (df_attend['name']==user_name) & (df_attend['department']==user_department)]
    if not check_match.empty:
        return True
    else:
        return False
#------
def mark_attendance(user_id,user_name,user_department,user_date):
    if not os.path.exists("attendance.csv"):
        return True
    df_attend=pd.read_csv("attendance.csv")
    df_attend['id'] =df_attend['id'].astype(str).str.strip()
    df_attend['name'] =df_attend['name'].str.strip().str.lower()
    df_attend['department'] =df_attend['department'].str.strip().str.lower()
    df_attend['date']=df_attend['date'].str.strip()

    check_date=df_attend[(df_attend['id']==user_id) & (df_attend['name']==user_name) &
                (df_attend['department']==user_department) & (df_attend['date']==user_date)]

    if check_date.empty:
        return True
    else:
        return False
#----------------------------------------MAIN-----------------------------------------------------
st.markdown("""
    <style>
    
    .stApp {
        background-color: #6495ED;  /* Very light blue */
    }
    input {
        color: #000000 !important;
        background-color: #d4ecff !important;
        border: 1px solid #666;
        border-radius: 6px;
    }
     label {
        color: #003366 !important;
    }
    </style>
""", unsafe_allow_html=True)

create_employee_file()
now = datetime.now()
date = now.strftime('%d-%m-%Y')
time = now.strftime('%H:%M:%S')

st.header("🗓️Employee Attendance System")
st.markdown(f" Date:🗓️ {now.strftime('%d-%m-%Y')}")
st.markdown(f" Time:⏰{now.strftime('%H:%M:%S')}")
st.title("Enter your details")

user_id =st.text_input("ID").strip()
user_name=st.text_input("Name").strip().lower()
user_department=st.text_input("Department").strip().lower()

if st.button("Mark Attendance"):
    if check_user_data(user_id,user_name,user_department):

        if mark_attendance(user_id,user_name,user_department,date):
            data={'id':user_id,'name':user_name,
              'department':user_department,'date':date,'time':time}
            data_df = pd.DataFrame([data])
            data_df.to_csv("attendance.csv", mode='a', header=not os.path.exists("attendance.csv"), index=False)
            st.success("Attendance marked successfully")
        else:
            st.warning("Attendance has been marked already for today")
    else:
        st.error("Please enter a valid data")
