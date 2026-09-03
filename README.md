# Payroll Calculator

Payroll Calculator is a python based applicaton that provides
total weekly hours worked for individual employees and sums
total weekly payroll.

## Application

### Payroll Calculator Main

![Payroll Calculator Main Screen](screenshots/payroll_calc.png)

### Payroll Calculator Remove Entry

![Payroll Calculator Remove Entry Popup](screenshots/payroll_remove.png)

### Payroll Calculator Save / Email DataFrame

![Payroll Calculator Save / Email DataFrame](screenshots/payroll_save.png)

## Overview

Employee hours are calculated by taking in string format
for each individual employee's clock in and clock out 
times and converting them to military time for calculations.
Time is converted to decimal time so it can be added for 
total weekly payroll hours. Files can be saved as CSV or TXT
with option to email the file or not.

## Features

Individual employee entry
AM/PM options
Calculates daily hours worked
Sums weekly totals
Appends each employee to Payroll DataFrame
Ability to remove entry or overwrite
Multiple save format options

## Technologies

Python
Pandas
Tkinter
EmailMessage

## Project Structure

'main_calc.py' - Main application and graphical user interface

# Purpose

This project was built to reduce the time it takes to 
calculate weekly payroll which involves dividing the 
minutes portion of clock in & clock out times by 60
to convert to decimal time and manually adding all hours
together for each individual employee.