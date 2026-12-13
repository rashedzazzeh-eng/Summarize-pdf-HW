import streamlit as st
from groq import Groq
import PyPDF2
import io
st.title("Welcome to your summarizing area!")
uploaded_file = st.file_uploader("upload a pdf here", type=['pdf'])
client = Groq(api_key=st.secrets["api_key"])
if uploaded_file is not None:
    pdf_reader = PyPDF2.PdfReader(io.BytesIO(uploaded_file.read()))
    pdf_text = ""

    for page in pdf_reader.pages:
        pdf_text += page.extract_text() or ""

    if pdf_text.strip():
        st.info(f"text extracted from {len(pdf_reader.pages)} pages")
        text_from_pdf = pdf_text
    else:
        st.warning("Are you joking?! your pdf is empty!")
else:
    text_from_pdf = ""
text = st.text_area("Input a text",height=200, value=text_from_pdf)
if st.button("Summarize it"):
    if len(text.split()) < 10:
        st.warning("Oh no! This text is short, try to increase the words more than 10")
    else:
        with st.spinner("One minute plz, summarizing...."):
            response = client.chat.completions.create(model="openai/gpt-oss-120b",messages=[{"role":"system","content":"you are a helpful assistant summarize the text in the same language in 5 or 8 sentences"} ,{"role":"user", "content":text}])
            st.success(response.choices[0].message.content)