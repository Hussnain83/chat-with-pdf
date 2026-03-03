from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
import json

def get_quiz_chain(api_key):
    """
    Creates a chain for generating quiz questions in structured format.
    Returns questions in JSON format for interactive quiz mode.
    """
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0.5
    )

    template = """You are an expert at creating educational quiz questions.
    Based on the following document, generate 5 multiple choice questions.
    
    IMPORTANT: Return your response as a valid JSON array. Each question should be an object with:
    - "question": the question text
    - "options": array of 4 options (just the text, no letters)
    - "correct_answer": the index (0-3) of the correct option
    - "explanation": brief explanation of why the answer is correct
    
    Example format:
    [
        {{
            "question": "What is the capital of France?",
            "options": ["London", "Berlin", "Paris", "Madrid"],
            "correct_answer": 2,
            "explanation": "Paris is the capital and largest city of France."
        }}
    ]
    
    Document:
    {text}
    
    Return ONLY the JSON array, no other text:"""
    
    prompt = ChatPromptTemplate.from_template(template)

    quiz_chain = (
        {"text": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return quiz_chain

def parse_quiz_questions(response_text):
    """
    Parse the LLM response to extract quiz questions.
    Handles cases where response might have markdown code blocks.
    """
    try:
        # Remove markdown code blocks if present
        cleaned = response_text.strip()
        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]
        if cleaned.startswith("```"):
            cleaned = cleaned[3:]
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]
        cleaned = cleaned.strip()
        
        # Parse JSON
        questions = json.loads(cleaned)
        return questions
    except json.JSONDecodeError:
        # Fallback: return error message
        return None