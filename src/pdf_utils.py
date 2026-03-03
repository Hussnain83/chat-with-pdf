# Import PdfReader to read and extract text from PDF files
from PyPDF2 import PdfReader

# Import text splitter from LangChain to split large text into smaller chunks
from langchain_text_splitters import RecursiveCharacterTextSplitter


# Function to extract text from one or multiple PDF files
def get_pdf_text(pdf_docs):
    # Initialize an empty string to store all extracted text
    text = ""

    # Loop through each uploaded PDF file
    for pdf in pdf_docs:
        # Create a PdfReader object to read the PDF
        pdf_reader = PdfReader(pdf)

        # Loop through each page of the PDF
        for page in pdf_reader.pages:
            # Extract text from the current page
            extract = page.extract_text()

            # Check if the page contains text (not image-only)
            if extract:
                # Add the extracted text to the main text variable
                text += extract

    # Return the complete extracted text from all PDFs
    return text


# Function to split large text into smaller chunks for embeddings
def get_text_chunks(text):
    # Create a RecursiveCharacterTextSplitter object
    # It splits text in a smart way while keeping context
    text_splitter = RecursiveCharacterTextSplitter(
        # Order of separators used to split text naturally
        separators=["\n\n", "\n", ".", " "],

        # Maximum size of each text chunk (in characters)
        chunk_size=1000,

        # Overlap between chunks to maintain context
        chunk_overlap=200,
    )

    # Split the text into chunks and return them as a list
    return text_splitter.split_text(text)
