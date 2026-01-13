"""
Question Answering System - Main Entry Point

This module provides a command-line interface for the QA system.
"""

import argparse
import sys
from qa_system.pipeline import QAPipeline
from qa_system.utils import format_result, validate_qa_input


def main():
    """
    Main function for command-line interface.
    """
    parser = argparse.ArgumentParser(
        description='Question Answering System using BERT'
    )
    
    parser.add_argument(
        '--question', '-q',
        type=str,
        help='Question to answer'
    )
    
    parser.add_argument(
        '--context', '-c',
        type=str,
        help='Context document to answer from'
    )
    
    parser.add_argument(
        '--file', '-f',
        type=str,
        help='Path to context file'
    )
    
    parser.add_argument(
        '--model', '-m',
        type=str,
        default='distilbert-base-uncased-distilled-squad',
        help='Model name to use'
    )
    
    parser.add_argument(
        '--batch', '-b',
        action='store_true',
        help='Enable batch mode (multiple Q&A)'
    )
    
    args = parser.parse_args()
    
    qa = QAPipeline(model_name=args.model)
    
    if args.file:
        print(f"Loading context from: {args.file}")
        qa.load_from_file(args.file)
        print(f"Context loaded successfully!")
        
    if args.context:
        qa.load_context(args.context)
        print("Context loaded successfully!")
        
    if args.question:
        is_valid, error_msg = validate_qa_input(args.question, qa.current_context or "")
        if not is_valid:
            print(f"Error: {error_msg}")
            sys.exit(1)
            
        print("\nAnswering question...")
        result = qa.answer(args.question)
        print("\n" + "="*50)
        print(format_result(result))
        print("="*50 + "\n")
        
    elif args.batch:
        questions = [
            "What is BERT?",
            "How many parameters does BERT-Base have?",
            "What is masked language modeling?"
        ]
        
        print("\nAnswering multiple questions...")
        results = qa.answer_multiple(questions)
        
        for i, result in enumerate(results, 1):
            print(f"\n{'='*50}")
            print(f"Q{i}: {result['question']}")
            print(f"A{i}: {result['answer']}")
            print(f"Confidence: {result['score']:.4f}")
            print("="*50)
            
    else:
        print("Example usage:")
        print("  python main.py -q 'What is BERT?' -c 'BERT is a language model...'")
        print("  python main.py -f data/sample_documents/bert_intro.txt -q 'What is BERT?'")
        print("  python main.py -f data/sample_documents/bert_intro.txt -b")


if __name__ == "__main__":
    main()
