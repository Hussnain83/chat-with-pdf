from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

def get_summary_chain(api_key):
    """
    Creates a chain specifically for summarizing PDF documents.
    Takes raw text as input and returns a comprehensive summary.
    """
    # Initialize the LLM with same settings as conversation chain
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0.3
    )

    # Create a prompt template optimized for summarization
    template = """You are an expert at summarizing documents. 
    Please provide a concise summary of the following document in 1-2 paragraphs.
    Focus on the main idea, key points, and most important findings.
    Keep it brief and to the point - capture the essence without excessive detail.
    
    Document:
    {text}
    
    Summary:"""
    
    prompt = ChatPromptTemplate.from_template(template)

    # Build the summary chain: text -> prompt -> LLM -> string output
    summary_chain = (
        {"text": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return summary_chain