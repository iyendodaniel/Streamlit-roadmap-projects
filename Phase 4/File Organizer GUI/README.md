# 🗂️ File Organizer GUI (Streamlit)

A simple Streamlit app that helps you **organize messy folders** (like Downloads) by automatically sorting files into subfolders based on their extensions.

---

## 📌 Features

- Enter the full path of a folder
- Auto-organizes files by type (Videos, Docs, Photos, Music, Archives, etc.)
- Creates folders and moves files into their respective categories
- Keeps your system neat with **one click**

---

## 🧰 Technologies Used

- Python
- [Streamlit](https://streamlit.io/)
- `os` for path handling
- `shutil` for moving files
- `os.path.splitext()` for file extension checks

---

## 📁 Folder Structure

File_Organizer_GUI/
│
├── file_organizer.py # Streamlit app logic
├── screenshot.png # UI preview (optional)
├── README.md # You're reading it!

---

## ▶️ How to Use

1. Install Streamlit (if not already):
  pip install streamlit
2. Run the app:
  streamlit run app.py
3. Paste the full path to the folder you want to organize:
  C:\Users\Daniel\Downloads
4. Click the Organize My Files button.

## File Grouping Logic
The app uses a dictionary like this to group files:

file_types = {
    "Videos": [".mp4", ".mkv"],
    "Photos": [".jpg", ".png"],
    "Docs": [".pdf", ".docx"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"],
    "Applications": [".exe", ".msi"]
}
Files are matched based on their extensions and moved into matching folders. If no category matches, they're moved to Other Downloads.

## What You'll Learn
- System automation using Python
- Building a basic Streamlit GUI
- Working with os, shutil, and splitext()
- Automating repetitive file-cleanup tasks


## 📸 Screenshot

![Personal Greeter App](screenshot.png)

---

Made by Iyendo Daniel Okeoghene
@Seeker — aspiring backend developer, automation engineer, and ethical hacker.