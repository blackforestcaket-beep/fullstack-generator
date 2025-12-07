# app.py (Flask Backend API)
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
import tempfile

app = Flask(__name__)
CORS(app)

# Initialize generator
generator = AIProjectGenerator()

@app.route('/api/generate', methods=['POST'])
def generate_project():
    data = request.json
    user_prompt = data.get('prompt', '')
    config = data.get('config', {})
    
    # Analyze prompt
    project_spec = generator.analyze_prompt(user_prompt)
    
    # Apply user config
    if config:
        project_spec.tech_stack.update(config.get('tech_stack', {}))
        project_spec.database_type = config.get('database', project_spec.database_type)
    
    # Generate project
    project_path = generator.generate_project(project_spec)
    
    # Create zip
    zip_path = generator.create_zip(project_path)
    
    return jsonify({
        'success': True,
        'project_id': os.path.basename(project_path),
        'download_url': f'/api/download/{os.path.basename(zip_path)}'
    })

@app.route('/api/download/<filename>')
def download_project(filename):
    filepath = os.path.join('temp_projects', filename)
    return send_file(filepath, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)