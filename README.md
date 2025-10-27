# Birthday Wisher (Practice Project)

A simple Python automation script that sends personalized birthday emails based on data from a CSV file.  
⚠️ This is an old practice project, kept here for learning and archive purposes.


## 🧠 About
This small project was made to practice:
- File handling and CSV operations
- Date comparison using `datetime`
- Email automation with `smtplib`
- Secure credentials handling using `.env`


## ⚙️ How It Works
1. Reads data from `birthdays.csv` (columns: name, email, year, month, day)
2. Checks if today's date matches any record
3. Picks a random letter template from `/letter_templates`
4. Sends a personalized email automatically


## 🪄 Usage
1. Create a `.env` file with your credentials (not committed to GitHub):
   ```bash
   MY_EMAIL=your@email.com
   MY_PASSWORD=your_email_password
2. Prepare your birthday list:
The real birthdays.csv file should have this structure:
name,email,year,month,day
John,john@example.com,1992,7,21
3. Run the program: python main.py
