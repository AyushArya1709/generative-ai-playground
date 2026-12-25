from langchain_community.document_loaders import TextLoader
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model_name = "openai/gpt-oss-120b" #Active model on Groq

model = ChatGroq(model = model_name)

prompt = PromptTemplate(
    template = 'Write a summary for the following poem - \n {poem}',
    input_variables = ['poem']
)

parser = StrOutputParser()

import os

file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cricket.txt')

loader = TextLoader(file_path, encoding='utf-8')

docs = loader.load()

print(type(docs))

print(type(docs[0]))

print(len(docs))

print(docs[0])

print(docs[0].page_content)

print(docs[0].metadata)

chain = prompt | model | parser

print(chain.invoke({'poem':docs[0].page_content}))