import streamlit as st
import os
import shutil

file_types = {
    "Videos": [".mp4", ".mkv", ".mov"],
    "Photos": [".jpg", ".jpeg", ".png", ".gif"],
    "Docs": [".pdf", ".docx", ".doc", ".txt"],
    "Music": [".mp3", ".wav", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Applications": [".msi", ".exe"]
}

st.title("File Organizer GUI")
folder_path = st.text_input("Enter the full folder path you want to organize:")
button = st.button("Organize My Files")

if button:
    if not folder_path:
        st.warning("Please input a folder path.")
    else:
        try:
            for file in os.listdir(folder_path):
                full_path = os.path.join(folder_path, file)

                if os.path.isfile(full_path):
                    name, ext = os.path.splitext(file)
                    category_found = None

                    for category, type_list in file_types.items():
                        if ext.lower() in type_list:
                            category_found = category
                            break

                    if not category_found:
                        category_found = "Other Downloads"

                    destination_folder = os.path.join(folder_path, category_found)
                    os.makedirs(destination_folder, exist_ok=True)

                    destination_path = os.path.join(destination_folder, file)
                    shutil.move(full_path, destination_path)

                    st.success(f"{file} moved to '{category_found}'")
        except Exception as e:
            st.warning(f"Something went wrong: {e}")
