from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
import os

folder_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'books')

loader = DirectoryLoader(
    path=folder_path,
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

docs = loader.load()

#print(len(docs))

print(docs[327].page_content)
print(docs[327].metadata)