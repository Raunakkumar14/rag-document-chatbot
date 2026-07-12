from langchain_community.document_loaders import WebBaseLoader

URL="https://www.oreilly.com/library/view/learning-python-5th/9781449355722/ch01.html"

data=WebBaseLoader(URL)
docs=data.load()
print(docs[0].page_content)