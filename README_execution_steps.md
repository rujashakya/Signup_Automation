# Signup Automation on Authorized Partner Website

## Overview
This Python script automates the initial signup process on the [Authorized Partner](https://authorized-partner.netlify.app/login) website using Selenium.  
It currently covers the "Agreeing to the Terms of Services" part and “Set Up Your Account” section filling the basic user information and clicking "Next".  

The script demonstrates handling of **both invalid and valid inputs** for testing purposes. 

Note: Due to time constraints and travel during the festival period, the full signup flow beyond this point is not automated.


## Prerequisites
- Python 3.x installed

## Dependencies
Install the required Python packages using pip:

```bash
pip install selenium webdriver-manager
```

## How to Run the Script

- Open PyCharm or a terminal and navigate to the project folder.

- Ensure all files (signup_automation_script.py, README_execution_steps.md, demo_video.mp4) are in the same folder.

- Run the script using: python signup_automation_script.py

The script will:

- Open Chrome and navigate to the login page

- Click the Signup link

- Accept the "Terms of Services and Privacy Policy" checkbox

- Click Continue

- Fill the "Set Up Your Account" section with invalid input first

- Refreshes the page and fill the fields with valid input

- Click Next to complete the initial account setup

## Test Data Used
Invalid Input (for validation testing)

First Name: (empty)

Last Name: Shakya

Email: email.com

Phone: 9843668879

Password: 123456

Confirm Password: 654321

## Valid Input (for successful signup)

First Name: Ruja

Last Name: Shakya

Email: tryruja@gmail.com

Phone: 9827110969

Password: Ruja@789

## Environment/Setup

Python 3.13

Selenium 4.x

Chrome Browser 140.x (my current version)

