import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import threading
import csv
import random

# Global flag
is_running = False

def load_contacts(file_path):
    contacts = []
    try:
        # Changed to utf-8-sig to handle potential Byte Order Marks from Excel
        with open(file_path, "r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Basic cleaning of keys to remove accidental whitespace
                clean_row = {k.strip(): v.strip() for k, v in row.items() if k}
                contacts.append(clean_row)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to read file: {e}")
    return contacts

def stop_automation():
    global is_running
    is_running = False
    log_area.insert(tk.END, "Stopping... Current task will finish then exit.\n")
    log_area.see(tk.END)

def generate_message(name, status):
    status = str(status).strip().lower()
    if status == "bestie":
        return f"Hey {name}! Just a reminder that you're awesome. Stop looking at your phone in class! "
    elif status == "slacker":
        return f"Ayo {name}! My code is working faster than you today. Wake up! "
    elif status == "genius":
        return f"Hey {name}, how does it feel to have a brain the size of a planet?"
    else:
        return f"Dear {name}, checking in!"

def start_automation():
    global is_running
    file_path = contacts_file_path.get()
    
    try:
        repeat_limit = int(repeat_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number for Repeat Count")
        return
    
    if not file_path:
        messagebox.showwarning("Warning", "Please select a contacts CSV file!")
        return

    is_running = True
    start_button.config(state=tk.DISABLED)
    stop_button.config(state=tk.NORMAL)
    
    def run():
        global is_running
        contacts = load_contacts(file_path)
        if not contacts:
            log_area.insert(tk.END, "❌ No contacts found in file.\n")
            is_running = False
            root.after(0, lambda: start_button.config(state=tk.NORMAL))
            return

        # Initialize driver
        try:
            driver = webdriver.Chrome()
            driver.get("https://web.whatsapp.com/")
            messagebox.showinfo("WhatsApp Auth", "Scan QR code, wait for chats to load fully, then click OK.")
            
            wait = WebDriverWait(driver, 15)

            for contact in contacts:
                if not is_running: 
                    break
                
                # Extract data
                c_name = contact.get("ContactName")
                p_name = contact.get("PersonName")
                status = contact.get("Status")
                
                if not c_name:
                    continue

                try:
                    # 1. Search for contact (Using generic side-pane selector)
                    search_box = wait.until(EC.element_to_be_clickable((By.XPATH, '//div[@id="side"]//div[@contenteditable="true"]')))
                    search_box.click()
                    
                    # Clear search box thoroughly
                    search_box.send_keys(Keys.CONTROL + "a")
                    search_box.send_keys(Keys.BACKSPACE)
                    time.sleep(0.5)
                    
                    # Type name
                    search_box.send_keys(c_name)
                    time.sleep(1.5) # WAIT for WhatsApp to perform the search

                    # 2. Select the first result by pressing ENTER
                    search_box.send_keys(Keys.ENTER)
                    time.sleep(0.7)

                    # 3. Check if the Message Box loaded (Validation)
                    # We look for the main chat message box to confirm we entered a chat
                    msg_box_xpath = '//div[@id="main"]//div[@contenteditable="true"]'
                    msg_box_element = wait.until(EC.presence_of_element_located((By.XPATH, msg_box_xpath)))
                    
                    personalized_message = generate_message(p_name, status)

                    # 4. Sending Loop
                    for i in range(repeat_limit):
                        if not is_running: break
                        msg_box_element.send_keys(personalized_message)
                        time.sleep(0.1)
                        msg_box_element.send_keys(Keys.ENTER)
                        
                        log_area.insert(tk.END, f"✅ Sent to {c_name} ({i+1}/{repeat_limit})\n")
                        log_area.see(tk.END)
                        time.sleep(0.3)

                    time.sleep(random.uniform(0.3, 2.0))

                except Exception as e:
                    # If we time out waiting for msg_box_element, it means Enter didn't open a chat (Contact not found)
                    log_area.insert(tk.END, f"❌ Failed to find/open chat for: {c_name}\n")
                    log_area.see(tk.END)
                    print(f"Error for {c_name}: {e}")
                    
                    # Optional: Clear search box if failed so next one starts fresh
                    try:
                        driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ESCAPE)
                    except:
                        pass
        
        except Exception as driver_error:
            messagebox.showerror("Driver Error", f"Browser failed: {driver_error}")

        log_area.insert(tk.END, "--- Automation Finished ---\n")
        is_running = False
        start_button.config(state=tk.NORMAL)
        stop_button.config(state=tk.DISABLED)

    threading.Thread(target=run, daemon=True).start()

# GUI Setup
root = tk.Tk()
root.title("WhatsApp Automation Pro (Fixed)")
root.geometry("500x550")

contacts_file_path = tk.StringVar()

tk.Label(root, text="Step 1: Select CSV File", font=("Arial", 9, "bold")).pack(pady=5)
file_frame = tk.Frame(root)
file_frame.pack()
tk.Entry(file_frame, textvariable=contacts_file_path, width=40).pack(side=tk.LEFT, padx=5)
tk.Button(file_frame, text="Browse", command=lambda: contacts_file_path.set(filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")]))).pack(side=tk.LEFT)

tk.Label(root, text="Step 2: Settings", font=("Arial", 9, "bold")).pack(pady=10)
settings_frame = tk.Frame(root)
settings_frame.pack()
tk.Label(settings_frame, text="Messages per contact:").pack(side=tk.LEFT)
repeat_entry = tk.Entry(settings_frame, width=5)
repeat_entry.insert(0, "1")
repeat_entry.pack(side=tk.LEFT, padx=5)

start_button = tk.Button(root, text="START AUTOMATION", command=start_automation, bg="#25D366", fg="white", font=("Arial", 10, "bold"), height=2, width=30)
start_button.pack(pady=10)

stop_button = tk.Button(root, text="STOP EMERGENCY", command=stop_automation, bg="#FF2E2E", fg="white", font=("Arial", 10, "bold"), width=30, state=tk.DISABLED)
stop_button.pack(pady=5)

tk.Label(root, text="Activity Log:").pack(pady=5)
log_area = scrolledtext.ScrolledText(root, width=60, height=12, bg="#f0f0f0")
log_area.pack(pady=5)

root.mainloop()