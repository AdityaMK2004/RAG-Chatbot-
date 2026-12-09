
import pdfplumber
import streamlit as st 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import  OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough


OPENAI_API_KEY = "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"


st.header("my first chatbot ")

with st.sidebar:
    st.title ("your documents")
    file = st.file_uploader("upload a PDF file and start asking questions", type= "pdf")

# extract contents from the pdf and chunck it
if file is not None:
    #extract text from it 
    with pdfplumber.open(file) as pdf:
        text =" "
        for page in pdf .pages:
            text +=page.extract_text()+ "\n"
    st.write(text)

    #split next into chuncks
    text_splitter = RecursiveCharacterTextSplitter(
        separators=["\n\n","\n",".",",",""],
        chunk_size = 1000,
        chunk_overlap=200
    )
    chunks = text_splitter.split_text(text)
    #st.write(chunks)

    # generating embeddings
    embeddings = OpenAIEmbeddings(
        model = "text-embedding-3-small",
        openai_api_key= OPENAI_API_KEY
    )

    # store embeddings in vector db 
    vector_store = FAISS.from_texts(chunks,embeddings)

    #get user question
    user_question = st.text_input("type your question  here")


    # generate answer
    #question -> embedding -> similarity search -> results to LLM -> response
                # (chain of events happening)

    def format_docs(docs):
        return "\n\n".join([doc.page_content for doc  in docs])
        
    
    retriever = vector_store.as_retriever(
        search_type = "mmr",
        search_kwargs={"k": 4}
    )

    # define LLM and prompts
    llm = ChatOpenAI(
        model= " gpt-40-mini",
        temperature=0.3,
        max_tokens= 1000,
        openai_api_key = OPENAI_API_KEY

    ) 

    #provide the prompts
    prompt = ChatPromptTemplate.from_messages([
    ("system", 
     "You are a helpful assistant answering questions about a PDF document.\n\n"
     "Guidelines:\n"
     "1. Provide complete, well-explained answers using the context below.\n"
     "2. Include relevant details, numbers, and explanations to give a thorough response.\n"
     "3. If the context mentions related information, include it to give fuller picture.\n"
     "4. Only use information from the provided context - do not use outside knowledge.\n"
     "5. Summarize long information, ideally in bullets where needed\n"
     "6. If the information is not in the context, say so politely.\n\n"
     "Context:\n{context}"),
    ("human", "{question}")
])
    
    chain = ( 

            {"context " : retriever | format_docs , "question" : RunnablePassthrough()}
            | prompt 
            | llm
            | StrOutputParser()           
    )

    #when to invoke chain ,when user ask question
    if user_question :
        response= chain.invoke(user_question)
        st.write(response)