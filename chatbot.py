import streamlit as st
with st.sidebar:
    st.header('This is side bar')
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/4/4d/Cat_November_2010-1a.jpg/960px-Cat_November_2010-1a.jpg")
messages = st.container()
if prompt := st.chat_input('Say something'):
    messages.chat_message('user').write(prompt)
    messages.chat_message('assistant').write(f'Echo: {prompt}')