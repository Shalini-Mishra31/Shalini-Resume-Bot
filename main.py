import streamlit as st
from llm import llm

st.title('Shalini Chat Bot')

user_input = st.chat_input('Enter your message')


if user_input:

    if user_input.lower() == 'end':
        with st.chat_message('assistant'):
            st.write('Thank you for talking')

    else:
        messages = llm(user_input)

        for i in messages:
            if i['role'] == 'user':
                with st.chat_message('user'):
                    st.write(i['content'])
            if i['role'] == 'assistant':
                with st.chat_message('assistant'):
                    st.write(i['content'])