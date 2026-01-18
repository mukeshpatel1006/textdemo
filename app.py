import streamlit as st
from deep_translator import GoogleTranslator
from langdetect import detect
import pytesseract
import fitz
from PIL import Image
import io
from docx import Document

translator = GoogleTranslator(source='auto', target='hi')

st.set_page_config(page_title="Text to Hindi Converter", layout="wide")
st.title("📄 Text to Hindi Converter (OCR + Translation)")

st.sidebar.header("Upload File")
uploaded_file = st.sidebar.file_uploader(
    "Upload PDF or Image",
    type=["pdf", "png", "jpg", "jpeg"]
)

def create_docx(text):
    doc = Document()
    doc.add_paragraph(text)
    buffer = io.BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer

if uploaded_file:
    extracted_text = ""

    if uploaded_file.type == "application/pdf":
        pdf = fitz.open(stream=uploaded_file.read(), filetype="pdf")
        for page in pdf:
            extracted_text += page.get_text()
    else:
        image = Image.open(uploaded_file)
        extracted_text = pytesseract.image_to_string(image)

    extracted_text = extracted_text.strip()

    if not extracted_text:
        st.error("❌ No text found")
    else:
        lang = detect(extracted_text)

        st.subheader("Detected Language")
        st.write(lang)

        st.subheader("Extracted Text")
        st.write(extracted_text)

        translated_text = translator.translate(extracted_text)

        st.subheader("Translated Hindi Text")
        st.write(translated_text)

        docx_file = create_docx(translated_text)

        st.download_button(
            "📥 Download Hindi DOCX",
            data=docx_file,
            file_name="translated_hindi.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )
else:
    st.info("👈 Upload a PDF or Image file from sidebar")
