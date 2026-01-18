WhatsApp Automation Pro (Python + Selenium)
A desktop-based WhatsApp Web automation tool built with Python, Selenium, and Tkinter.
This application allows you to send personalized, repeated messages to multiple WhatsApp contacts using a CSV file — with a clean GUI and controlled execution.

⚠️ Educational Use Only
This project is intended for learning automation, GUI design, and Selenium usage. Misuse may violate WhatsApp’s Terms of Service.

🚀 Features
GUI-based automation (no terminal usage required)

CSV-driven contact management

Personalized message generation

Multiple messages per contact

Start / Emergency Stop controls

Live activity logs

Randomized delays to reduce bot-like behavior

UTF-8 CSV support (Excel compatible)

🛠️ Technologies Used
Python 3.9+

Selenium WebDriver

Tkinter (GUI)

ChromeDriver

WhatsApp Web

📂 Project Structure
📦 WhatsApp-Automation-Pro
 ┣ 📜 Final Version WABot.py
 ┣ 📜 README.md
 ┗ 📜 contacts.csv   (example)
📋 Prerequisites
Before running the project, ensure you have:

1. Python Installed
Check version:

python --version
Required: Python 3.9 or higher

2. Google Chrome Installed
Make sure Chrome browser is installed and updated.

3. ChromeDriver Installed
Download ChromeDriver matching your Chrome version

https://chromedriver.chromium.org/downloads

Place it:

In the same folder as the script OR

Add it to your system PATH

4. Required Python Libraries
Install dependencies using:

pip install selenium
(Tkinter is included with standard Python installations.)

📄 CSV File Format
Your contacts file must be a CSV with the following headers:

ContactName,PersonName,Status
Example:
ContactName,PersonName,Status
Ali Khan,Ali,bestie
Ahmed Raza,Ahmed,slacker
Usman Noor,Usman,genius
Column Explanation:
Column Name	Description
ContactName	Exact WhatsApp contact name
PersonName	Name used in message personalization
Status	Controls message style
🧠 Message Logic
Messages are generated dynamically based on Status:

Status	Message Type
bestie	Friendly & playful
slacker	Sarcastic
genius	Compliment
other	Default polite message
You can modify messages inside:

generate_message(name, status)
▶️ How to Run
Clone the repository:

git clone https://github.com/yourusername/WhatsApp-Automation-Pro.git
cd WhatsApp-Automation-Pro
Run the script:

python "Final Version WABot.py"
The GUI will open.

🖥️ Application Usage Guide
Step 1: Select CSV File
Click Browse

Select your contacts.csv

Step 2: Configure Settings
Set Messages per contact

Example: 3 sends the message 3 times to each contact

Step 3: Start Automation
Click START AUTOMATION

WhatsApp Web will open

Scan QR Code

Wait for chats to fully load

Click OK

Step 4: Monitor Logs
Activity appears in the log window

Success and failure messages are displayed

Emergency Stop
Click STOP EMERGENCY to safely stop after the current task.

🔒 Safety & Best Practices
Do not spam large volumes

Use reasonable delays

Test with a small contact list first

WhatsApp may temporarily restrict accounts for excessive automation

🐞 Common Issues & Fixes
Chrome Opens but Does Nothing
✔ Ensure QR is scanned
✔ Chats fully loaded
✔ Correct ChromeDriver version

Contact Not Found
✔ Ensure contact name matches exactly
✔ Contact must already exist in WhatsApp

CSV Not Loading
✔ Ensure UTF-8 encoding
✔ Header names must match exactly

📌 Customization Ideas
Add emoji support

Schedule messages

Media sharing

Message templates editor

Login profile persistence

📜 License
This project is licensed under the MIT License.
You are free to use, modify, and distribute with attribution.

👤 Author
Shah Fahad Wahidi
Software Engineering Student
Automation & Python Enthusiast

⭐ Support
If this project helped you:

Star the repository ⭐

Fork it 🍴

Improve it 🚀
