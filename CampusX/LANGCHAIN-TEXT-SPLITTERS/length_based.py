from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
import os

file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dl-curriculum.pdf')

loader = PyPDFLoader(file_path)

docs = loader.load()

splitter = CharacterTextSplitter(
    chunk_size = 200,
    chunk_overlap = 0,
    separator = ''
)

result = splitter.split_documents(docs)

print(result[0].page_content)
