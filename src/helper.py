import fitz
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv("OPEN_API_KEY")
os.environ["OPEN_API_KEY"] = OPENAI_API_KEY

client = OpenAI(api_key = OPENAI_API_KEY)

def extract_text_from_pdf(uploaded_file):
    with fitz.open(uploaded_file, filetype="pdf") as doc:
        text = ""
        for page in doc:
            text += page.get_text()
    
    return text

#print(extract_text_from_pdf(r"C:\Users\Sumit Upadhyay\Desktop\Resume template\Sumit_Kumar_Upadhyaya_Resume_data.pdf"))

def ask_openai(prompt, max_tokens = 500):
    response = client.chat.completions.create(
        model = "gpt-5o",
        messages = [
            {
                "role" : "user",
                "content" : prompt
            }
         ],
        temperature = 0.7,
        max_tokens = max_tokens
    )
    return response.choices[0].message.content