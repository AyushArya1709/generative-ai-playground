from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
import os

folder_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'books')

loader = DirectoryLoader(
    path=folder_path,
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

docs = loader.lazy_load() # Lazy Loading: A technique in which data or resources are loaded only when they are needed, rather than loading everything upfront.

#print(len(docs))

for document in docs:
    print(document.metadata)