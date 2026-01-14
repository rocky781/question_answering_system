"""
Streamlit web application for Question Answering System

This module provides a simple web interface for the QA system using Streamlit.
"""

import streamlit as st
from qa_system import QAPipeline


def main():
    """Main function for Streamlit web app."""
    
    st.set_page_config(
        page_title="Question Answering System",
        page_icon="🤖",
        layout="wide"
    )
    
    st.title("🤖 Question Answering System")
    st.markdown("""
    This is a Question Answering system powered by **BERT** and Transformers.
    Upload a document or paste text, then ask questions to get instant answers!
    """)
    
    st.sidebar.header("Settings")
    
    model_option = st.sidebar.selectbox(
        "Select Model",
        [
            "distilbert-base-uncased-distilled-squad",
            "bert-base-uncased",
            "roberta-base"
        ],
        index=0
    )
    
    if 'qa_pipeline' not in st.session_state:
        st.session_state.qa_pipeline = QAPipeline(model_name=model_option)
    
    tab1, tab2 = st.tabs(["📝 Text Input", "📁 File Upload"])
    
    with tab1:
        context = st.text_area(
            "Enter your context/document text:",
            height=200,
            placeholder="Paste your text here..."
        )
        
    with tab2:
        uploaded_file = st.file_uploader(
            "Upload a text file",
            type=['txt']
        )
        
        if uploaded_file is not None:
            context = uploaded_file.read().decode("utf-8")
            st.success("File uploaded successfully!")
            
    if context:
        st.session_state.qa_pipeline.load_context(context)
        
        st.subheader("Ask a Question")
        
        question = st.text_input(
            "Enter your question:",
            placeholder="What would you like to know?"
        )
        
        if question:
            with st.spinner("Finding answer..."):
                result = st.session_state.qa_pipeline.answer(question)
                
            st.success("Answer found!")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Answer", result['answer'])
                
            with col2:
                st.metric("Confidence Score", f"{result['score']:.4f}")
                
        st.subheader("Or try these sample questions:")
        
        sample_questions = [
            "What is this about?",
            "Can you summarize the main points?"
        ]
        
        for sq in sample_questions:
            if st.button(sq):
                st.info(f"Question: {sq}")
                result = st.session_state.qa_pipeline.answer(sq)
                st.success(f"Answer: {result['answer']}")


if __name__ == "__main__":
    main()
