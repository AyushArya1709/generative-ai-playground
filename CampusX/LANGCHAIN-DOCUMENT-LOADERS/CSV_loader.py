from langchain_community.document_loaders import CSVLoader
import os

file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Social_Network_Ads.csv')

loader = CSVLoader(file_path) 

docs = loader.load()

print(len(docs))
print('The value of your 0th index is : \n ', docs[0])

