from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.chains.retrieval_qa.base import RetrievalQA

CHROMA_PATH = "chroma_db"

def process_pdf(file_path:str):
    loader = PyPDFLoader(file_path)

    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 1000,
        chunk_overlap = 200
    )

    chunks = splitter.split_documents(splitter)

    embeddings = OpenAIEmbeddings()

    vector_store = Chroma.form_documents(
        chunks,
        embeddings,
        persist_directory=CHROMA_PATH
    )

    vector_store.persist()

def ask_question(question:str):
    embeddings = OpenAIEmbeddings()

    db = Chroma(
        persists_directory=CHROMA_PATH,
        embedding_function=embeddings

    )

    retriever = db.as_retriever()

    llm = ChatOpenAI(model = "")

    qa = RetrievalQA.from_chain_type(
        llm = llm,
        retriever=retriever
    )

    return qa.run(question)

