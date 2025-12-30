from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()
os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")

#env setup now it is time for the prompt template

prompt = ChatPromptTemplate.from_messages(
    [   
        ("system", "You are a helpful assistant that helps user in a question."),
        ("user", "{question}")
    ]
)

# PROMPT IS ALSO SETUP now it is time for the llm model
llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)
output_parser =StrOutputParser()
chain = prompt | llm | output_parser

st.title("Question Answering with GPT-4o-mini")
input_text = st.text_input("Enter your question:")

if input_text:
    st.write(chain.invoke({"question": input_text}))