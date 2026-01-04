"""
Flask API Server for UI Enhancement Agent
Run this to use the web interface
"""
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import json
import tempfile
import zipfile
from pathlib import Path
import traceback
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui_agent.agent import UIEnhancementAgent

app = Flask(__name__, static_folder='web', static_url_path='')
CORS(app)


@app.route('/')
def index():
    """Serve the web interface"""
    return send_from_directory('web', 'index.html')


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'version': '1.0.0',
        'agent': 'UI Enhancement Agent'
    })


@app.route('/api/enhance', methods=['POST'])
def enhance_project():
    """
    Main enhancement endpoint
    Accepts JSON with markdown and optional files
    Returns enhanced files as JSON
    """
    try:
        # Get JSON data
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        markdown_text = data.get('markdown')
        api_key = data.get('api_key') or os.getenv('OPENAI_API_KEY')
        
        if not markdown_text:
            return jsonify({'error': 'Project markdown is required'}), 400
        
        if not api_key:
            return jsonify({
                'error': 'OpenAI API key required. Set OPENAI_API_KEY env var or provide in request'
            }), 400
        
        # Create temporary directory
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            
            # Save markdown
            md_path = temp_path / 'project.md'
            md_path.write_text(markdown_text)
            
            # Create project directory
            project_path = temp_path / 'project'
            project_path.mkdir()
            
            # If files are provided in the request, save them
            files = data.get('files', [])
            for file_data in files:
                file_path = project_path / file_data['path']
                file_path.parent.mkdir(parents=True, exist_ok=True)
                file_path.write_text(file_data['content'])
            
            # Initialize agent
            agent = UIEnhancementAgent(api_key=api_key)
            
            # Run enhancement
            result = agent.enhance_project(
                markdown_path=str(md_path),
                project_path=str(project_path)
            )
            
            # Return enhanced files
            return jsonify({
                'success': True,
                'metadata': result['metadata'],
                'enhanced_files': result['enhanced_files'],
                'file_count': len(result['enhanced_files'])
            })
            
    except Exception as e:
        error_trace = traceback.format_exc()
        print(f"Error: {error_trace}")
        return jsonify({
            'success': False,
            'error': str(e),
            'trace': error_trace
        }), 500


@app.route('/api/preview', methods=['POST'])
def preview_enhancement():
    """
    Preview what will be sent to LLM (dry run)
    Doesn't actually call the API
    """
    try:
        data = request.get_json()
        markdown_text = data.get('markdown', '')
        
        # Import needed modules
        from ui_agent.md_parser import extract_topic_and_description
        from ui_agent.search import search_inspiration
        
        # Extract metadata
        metadata = extract_topic_and_description(markdown_text)
        inspiration = search_inspiration(metadata['topic'])
        
        return jsonify({
            'success': True,
            'metadata': metadata,
            'inspiration': inspiration,
            'message': 'This is a preview - no API call was made'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    print("=" * 60)
    print("    UI Enhancement Agent - Web Server")
    print("    Server running on: http://localhost:5000")
    print("=" * 60)
    
    # Check if API key is set
    if not os.getenv('OPENAI_API_KEY'):
        print("⚠️  Warning: OPENAI_API_KEY not set in environment")
        print("   You'll need to provide it in the web interface\n")
    else:
        print("✓ OpenAI API key found in environment\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
