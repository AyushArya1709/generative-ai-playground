from langchain_community.document_loaders import PyPDFLoader
from langchain_community.document_loaders import AmazonTextractPDFLoader
from langchain_community.document_loaders import UnstructuredPDFLoader
import os

file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dl-curriculum.pdf')

#file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sample-scanned-page.pdf')

loader = PyPDFLoader(file_path)

#loader = UnstructuredPDFLoader(file_path)

docs = loader.load()

print(len(docs))

print(docs[0].page_content)

print(docs[0].metadata)