# Group 6 Classical Cryptography Suite

Welcome to the Group 6 Classical Cryptography Suite! This project is part of our Computer Security course. It is a simple web-based application that allows users to encrypt and decrypt messages using five classical cryptographic techniques. We developed it using Python, Flask, HTML, CSS, and JavaScript.

## 1. Implemented Ciphers

The application supports the following five ciphers:

1. Caesar Cipher Using a Key Phrase
2. Playfair Cipher
3. Vigenère Cipher
4. Rail Fence Cipher
5. Simple Columnar Transposition

## 2. Requirements

Before running the project, make sure you have:

- Python 3 installed
- Flask installed through the project requirements
- A modern web browser
- Visual Studio Code (recommended)

## 3. How to Run the Project

Follow these steps to run the application on Windows.

**Step 1: Open the project**

Open the `computer_security` folder in Visual Studio Code, then open the integrated terminal.

**Step 2: Activate the virtual environment**

We use an existing Python virtual environment named `venv`. Activate it using the command for your terminal.

PowerShell:
```powershell
venv\Scripts\Activate.ps1
```

Command Prompt (CMD):
```cmd
venv\Scripts\activate.bat
```

Once activated, you should see `(venv)` at the beginning of your terminal line.

**Step 3: Install the required packages**

Run this command if the project dependencies have not already been installed:

```bash
pip install -r requirements.txt
```

**Step 4: Start the application**

```bash
python app.py
```

**Step 5: Open the application**

Open your web browser and visit:

http://127.0.0.1:5000/

You can now select a cipher and try encrypting or decrypting messages.

To stop the application, press `CTRL + C` in the terminal. When you finish, type `deactivate` to leave the virtual environment.

## 4. Project Structure

```text
computer_security/
├── venv/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## 5. Important Notes

- **Playfair Cipher:** Converts J to I and processes messages in pairs. Extra X characters inserted during encryption may remain after decryption.
- **Columnar Transposition:** May add X characters as padding to complete the final row.
- **Rail Fence and Columnar Transposition:** Preserve spaces and punctuation as part of the message.
- **Security:** These algorithms are implemented for learning purposes. They are not suitable for protecting real-world confidential information.

---

**Course:** Computer Security  
**Group:** 6  
**Technologies:** Python, Flask, HTML5, CSS3, and JavaScript  
**Development Environment:** Python Virtual Environment (`venv`)