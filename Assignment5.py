# Program Name: Assignment5.py
# Course: IT3883/Section W01
# Student Name: Noah Lawhorn
# Assignment Number: Assignment#5
# Due Date: 11/16/25
# Purpose: This program creates and interacts with a database. The program takes data from a text file and uses it to find the average temp for certain days of the week.
# List Specific resources used to complete the assignment. W3Schools.com for Syntax purposes

import sqlite3

connect = sqlite3.connect('temperatures.db') #Connects to database
cursor = connect.cursor()

#Creates a table
cursor.execute("""
CREATE TABLE IF NOT EXISTS temperatures ( 
    ID INTEGER PRIMARY KEY AUTOINCREMENT, 
    Day_Of_Week TEXT,
    Temperature_Value REAL

)
""")

#Reads the input file and inserts data
with open("Assignment5input.txt","r") as file:
    for line in file:
        day, temp = line.split()
        cursor.execute("INSERT INTO temperatures (Day_Of_Week,Temperature_Value) VALUES (?,?)",
                        (day,float(temp)))
connect.commit()

#Computes average for those days
cursor.execute("SELECT AVG(Temperature_Value) FROM temperatures WHERE Day_Of_Week='Sunday'")
print("Average temperature for Sunday: ",cursor.fetchone()[0])

cursor.execute("SELECT AVG(Temperature_Value) FROM temperatures WHERE Day_Of_Week='Thursday'")
print("Average temperature for Thursday: ",cursor.fetchone()[0])

connect.close()