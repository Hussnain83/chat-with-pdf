from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

def get_mcq_chain(api_key):
    """
    Creates a chain specifically for generating MCQs from PDF documents.
    Takes raw text as input and returns multiple choice questions with answers.
    """
    # Initialize the LLM
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0.5  # Slightly higher for creative question generation
    )

    # Create a prompt template optimized for MCQ generation
    template = """You are an expert at creating educational multiple choice questions (MCQs).
    Based on the following document, generate 5 multiple choice questions that test key concepts and understanding.
    
    IMPORTANT: Use proper Markdown formatting for better readability:
    - Use **bold** for question numbers and option letters
    - Add line breaks between questions for clarity
    
    Format each question EXACTLY as shown below:
    
    **Q1: [Question text]**
    
    **A)** [Option A]
    **B)** [Option B]
    **C)** [Option C]
    **D)** [Option D]
    
    ✅ **Correct Answer: [Letter]**
    
    ---
    
    (Repeat for Q2, Q3, Q4, Q5)
    
    Document:
    {text}
    
    MCQs:"""
    
    prompt = ChatPromptTemplate.from_template(template)

    # Build the MCQ chain: text -> prompt -> LLM -> string output
    mcq_chain = (
        {"text": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return mcq_chain