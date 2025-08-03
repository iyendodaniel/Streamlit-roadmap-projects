import streamlit as st

st.title("📁 File Info Viewer")

uploaded_file = st.file_uploader("Upload a file")

if uploaded_file is not None:
    st.success("✅ File uploaded successfully!")
    st.write("**Filename:**", uploaded_file.name)
    st.write("**Filetype:**", uploaded_file.type)

    # Safe type check and content display
    if uploaded_file.type.endswith("plain") or uploaded_file.name.endswith(".txt"):
        content = uploaded_file.read().decode("utf-8")
        st.text_area("📄 File Content", content, height=200)

    elif uploaded_file.type.startswith("image"):
        st.image(uploaded_file, caption="🖼️ Image Preview", use_container_width=True)
else: 
    st.info("📤 Upload a file to see its details.")
