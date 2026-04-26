# 📸 QR Code Based Student Attendance System

A simple and efficient QR Code-based Attendance System built using Python and OpenCV.  
This project uses a webcam to scan QR codes and automatically marks attendance in a text file.

---

## 🚀 Features

- 📷 Real-time QR code scanning using webcam  
- 🧠 Detects and decodes QR codes instantly  
- 📝 Automatically records attendance  
- 🔁 Prevents duplicate entries  
- 🔔 Sound alert on successful scan  

---

## 🛠️ Tech Stack

- Python 🐍  
- OpenCV (cv2)  
- OS & Time modules  

---

## 📂 Project Structure
- camera_access.py
- main.py
- qr_generate.py
---

## ⚙️ How It Works

1. Generate QR codes for students using `qr_generate.py`
2. Run `main.py`
3. Webcam scans QR codes
4. If QR is valid:
   - Name is recorded in `attendance.txt`
   - Duplicate entries are ignored
   - A beep sound confirms attendance

---

## ▶️ Installation

```bash
pip install opencv-python
---

## ▶️ Run the project

python main.py
