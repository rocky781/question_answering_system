"""
API server module for Question Answering System

This module provides a simple REST API for the QA system using Flask.
"""

from flask import Flask, request, jsonify
from qa_system import QAPipeline

app = Flask(__name__)
qa_pipeline = None


def get_qa():
    """Get or initialize QA pipeline."""
    global qa_pipeline
    if qa_pipeline is None:
        model_name = request.args.get('model', 'distilbert-base-uncased-distilled-squad')
        qa_pipeline = QAPipeline(model_name=model_name)
    return qa_pipeline


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({'status': 'healthy'})


@app.route('/load-context', methods=['POST'])
def load_context():
    """Load context for answering questions."""
    data = request.get_json()
    
    if 'text' in data:
        context = data['text']
    elif 'file' in data:
        qa = get_qa()
        context = qa.load_from_file(data['file'])
    else:
        return jsonify({'error': 'No context provided'}), 400
        
    qa = get_qa()
    qa.load_context(context)
    
    return jsonify({'status': 'context loaded', 'length': len(context)})


@app.route('/answer', methods=['POST'])
def answer():
    """Answer a question."""
    data = request.get_json()
    
    question = data.get('question')
    context = data.get('context')
    
    if not question:
        return jsonify({'error': 'No question provided'}), 400
        
    qa = get_qa()
    
    result = qa.answer(question, context)
    
    return jsonify({
        'question': question,
        'answer': result['answer'],
        'score': result['score']
    })


@app.route('/answer-batch', methods=['POST'])
def answer_batch():
    """Answer multiple questions."""
    data = request.get_json()
    
    questions = data.get('questions', [])
    context = data.get('context')
    
    if not questions:
        return jsonify({'error': 'No questions provided'}), 400
        
    qa = get_qa()
    
    results = qa.answer_multiple(questions, context)
    
    return jsonify({'results': results})


if __name__ == '__main__':
    app.run(debug=True, port=5000)
