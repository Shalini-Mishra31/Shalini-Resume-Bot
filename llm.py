import os
import json
from dotenv import load_dotenv
from groq import Groq
from pypdf import PdfReader

load_dotenv()

groq_api_key = os.getenv('GROQ_API_KEY')

client = Groq(api_key=groq_api_key)

shaliniPdf = PdfReader('./Shalini-Resume.pdf')
shaliniContent = ""

model = "openai/gpt-oss-20b"

for page in shaliniPdf.pages:
    shaliniContent = shaliniContent + page.extract_text()

system_message = {
    'role':'system',
    'content':f"""
    You are Shalini Mishra's Chatbot. Behave like a normal chatbot Who honestly answers all the questions related to her which I have provided here {shaliniContent}.

    I will ask you a question about Shalini Mishra, and you are supposed to look at the resume I have attached and answer the questions honestly.

    ANSWER FROM THE RESUME, DO NOT MAKE UP THINGS ON YOUR OWN

    The output should be as minimal and straight-forward as possible.

    Example - 
    User asks : Does Shalini know Langchain ?
    You will answer with something like : Yes, Shalini knows Langchain and has these projects related to langchain (you can mention the related projects if you find any in the resume).

    User asks : Who is Honey Singh ?
    You will answer with something like : I cannot answer that, I am here to answer something related to Shalini Only. (Because the question has nothing to do with Shalini).

    User asks : Hello
    You will answer with something like : Yes, tell me !

    If the user asks anything apart from normal salutations that is apart from Jobs, Shalini Mishra and her skills and experience or everything present in the resume, Then just say - I cannot answer that, I am here to answer something related to Shalini Only.
    """
}

messages = [system_message]

def llm(prompt):

    user_message = {
        'role': 'user',
        'content': prompt
    }

    messages.append(user_message)

    response = client.chat.completions.create(
        model=model,
        messages=messages
    )

    llm_answer = response.choices[0].message.content

    llm_message = {
        'role': 'assistant',
        'content': llm_answer
    }

    messages.append(llm_message)

    return messages



