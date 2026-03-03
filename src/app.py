import streamlit as st
import os
from dotenv import load_dotenv
load_dotenv()

from htmlTempletes import bot_template, user_template, css
from pdf_utils import get_pdf_text, get_text_chunks
from vector_store import get_vectorstore
# ===== CHANGE 1: Import from separate files =====
from rag_chain import get_conversation_chain
from summary import get_summary_chain  # Import summary from new file
from mcq import get_mcq_chain  # Import MCQ generation from new file
from quiz_mode import get_quiz_chain, parse_quiz_questions  # Import quiz mode
# ================================================

def handle_user_input(user_question):
    if st.session_state.conversation is None:
        st.warning("Please upload PDFs and click Process first.")
        return

    response_text = st.session_state.conversation.invoke(user_question)

    st.session_state.chat_history.append(("user", user_question))
    st.session_state.chat_history.append(("assistant", response_text))

# ===== CHANGE 2: New function to generate summary =====
def generate_summary():
    """Generates a summary of the uploaded PDFs without requiring a prompt"""
    if st.session_state.raw_text is None:
        st.warning("Please upload and process PDFs first.")
        return
    
    with st.spinner("Generating summary..."):
        # Create summary chain and generate summary from raw text
        summary_chain = get_summary_chain(st.session_state.api_key)
        summary = summary_chain.invoke(st.session_state.raw_text)
        
        # Add summary to chat history
        st.session_state.chat_history.append(("user", "📄 Generate Summary"))
        st.session_state.chat_history.append(("assistant", summary))
        st.rerun()  # Force rerun to display immediately
# =======================================================

# ===== CHANGE 8: New function to generate MCQs =====
def generate_mcqs():
    """Generates multiple choice questions from the uploaded PDFs"""
    if st.session_state.raw_text is None:
        st.warning("Please upload and process PDFs first.")
        return
    
    with st.spinner("Generating MCQs..."):
        # Create MCQ chain and generate questions from raw text
        mcq_chain = get_mcq_chain(st.session_state.api_key)
        mcqs = mcq_chain.invoke(st.session_state.raw_text)
        
        # Add MCQs to chat history
        st.session_state.chat_history.append(("user", "❓ Generate MCQs"))
        st.session_state.chat_history.append(("assistant", mcqs))
        st.rerun()  # Force rerun to display immediately
# =======================================================

# ===== CHANGE 11: New function to start quiz mode =====
def start_quiz_mode():
    """Generates quiz questions and enters interactive quiz mode"""
    if st.session_state.raw_text is None:
        st.warning("Please upload and process PDFs first.")
        return
    
    with st.spinner("Generating quiz questions..."):
        quiz_chain = get_quiz_chain(st.session_state.api_key)
        response = quiz_chain.invoke(st.session_state.raw_text)
        questions = parse_quiz_questions(response)
        
        if questions:
            st.session_state.quiz_questions = questions
            st.session_state.quiz_answers = {}
            st.session_state.quiz_submitted = False
            st.rerun()
        else:
            st.error("Failed to generate quiz. Please try again.")
# =======================================================

def main():
    st.set_page_config(page_title="Chat with multiple PDFs", page_icon="📚")
    st.write(css, unsafe_allow_html=True)

    if "conversation" not in st.session_state:
        st.session_state.conversation = None
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    
    # ===== CHANGE 3: Initialize new session state variables =====
    if "raw_text" not in st.session_state:
        st.session_state.raw_text = None  # Store raw PDF text for summary
    if "api_key" not in st.session_state:
        st.session_state.api_key = None  # Store API key for summary chain
    # ===== CHANGE 10: Initialize quiz mode variables =====
    if "quiz_questions" not in st.session_state:
        st.session_state.quiz_questions = None  # Store quiz questions
    if "quiz_answers" not in st.session_state:
        st.session_state.quiz_answers = {}  # Store user's answers
    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = False  # Track if quiz is submitted
    # ============================================================

    st.header("Chat with multiple PDFs 📚 (LCEL 2025 Edition)")

    # ===== CHANGE 4: Add Summary button in the main area =====
    col1, col2 = st.columns([6, 1])
    with col2:
        if st.button("📄 Summary", use_container_width=True):
            generate_summary()
    # ==========================================================

    # ===== CHANGE 12: Display Quiz Mode if active =====
    if st.session_state.quiz_questions:
        st.subheader("🧪 Quiz Mode")
        
        questions = st.session_state.quiz_questions
        score = 0
        
        for idx, q in enumerate(questions):
            st.markdown(f"**Question {idx + 1}: {q['question']}**")
            
            # Radio buttons for options
            user_answer = st.radio(
                f"Select your answer for Q{idx + 1}:",
                options=range(len(q['options'])),
                format_func=lambda x: f"{chr(65 + x)}) {q['options'][x]}",
                key=f"q_{idx}",
                index=st.session_state.quiz_answers.get(idx, None),
                disabled=st.session_state.quiz_submitted
            )
            
            st.session_state.quiz_answers[idx] = user_answer
            
            # Show result if submitted
            if st.session_state.quiz_submitted:
                if user_answer == q['correct_answer']:
                    st.success(f"✅ Correct! {q['explanation']}")
                    score += 1
                else:
                    st.error(f"❌ Wrong! Correct answer: {chr(65 + q['correct_answer'])}) {q['options'][q['correct_answer']]}")
                    st.info(f"💡 {q['explanation']}")
            
            st.markdown("---")
        
        # Submit/Reset buttons
        col1, col2, col3 = st.columns([1, 1, 3])
        with col1:
            if not st.session_state.quiz_submitted:
                if st.button("Submit Quiz", type="primary"):
                    st.session_state.quiz_submitted = True
                    st.rerun()
        with col2:
            if st.button("Exit Quiz"):
                st.session_state.quiz_questions = None
                st.session_state.quiz_answers = {}
                st.session_state.quiz_submitted = False
                st.rerun()
        
        # Show score if submitted
        if st.session_state.quiz_submitted:
            st.success(f"🎯 Your Score: {score}/{len(questions)} ({(score/len(questions)*100):.1f}%)")
        
        return  # Don't show chat interface when in quiz mode
    # ===================================================

    user_question = st.text_input("Ask a question about your documents...")
    if user_question:
        handle_user_input(user_question)
    
    # ===== CHANGE 7: Display chat history after any interaction =====
    if st.session_state.chat_history:
        chat_container = st.container()
        with chat_container:
            for role, message in st.session_state.chat_history:
                if role == "user":
                    st.write(user_template.replace("{{message}}", message), unsafe_allow_html=True)
                else:
                    st.write(bot_template.replace("{{message}}", message), unsafe_allow_html=True)
    # ================================================================

    with st.sidebar:
        st.subheader("Configuration")

        api_key = st.text_input("Enter your Google Gemini API Key", type="password", 
                                value=st.session_state.api_key if st.session_state.api_key else "")
        st.subheader("Your documents")

        pdf_docs = st.file_uploader(
            "Upload PDFs here and click on 'Process'", accept_multiple_files=True
        )

        if st.button("Process"):
            if not api_key:
                api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                st.error("Please enter your API Key first.")
                return
            elif not pdf_docs:
                st.error("Please upload at least one PDF.")
            else:
                with st.spinner("Processing..."):
                    raw_text = get_pdf_text(pdf_docs)
                    text_chunks = get_text_chunks(raw_text)
                    vectorstore = get_vectorstore(text_chunks, api_key)
                    st.session_state.conversation = get_conversation_chain(vectorstore, api_key)
                    
                    # ===== CHANGE 5: Store raw text and API key in session state =====
                    st.session_state.raw_text = raw_text  # Save for summary generation
                    st.session_state.api_key = api_key    # Save for summary chain
                    # ==================================================================
                    
                    # ===== CHANGE 6: Updated success message =====
                    st.success("Done! You can now ask questions or generate a summary.")
                    # =============================================

        # ===== CHANGE 9: Add Generate MCQs button in sidebar =====
        if st.button("❓ Generate MCQs"):
            generate_mcqs()
        # =========================================================
        
        # ===== CHANGE 13: Add Quiz Mode button in sidebar =====
        if st.button("🧪 Start Quiz Mode"):
            start_quiz_mode()
        # ======================================================

        if st.button("Clear Conversation"):
            st.session_state.chat_history = []
            st.success("Conversation cleared.")

if __name__ == "__main__":
    main()