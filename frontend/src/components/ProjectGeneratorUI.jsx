// ProjectGeneratorUI.jsx
import React, { useState } from 'react';
import axios from 'axios';

const ProjectGeneratorUI = () => {
  const [prompt, setPrompt] = useState('');
  const [config, setConfig] = useState({
    backend: 'node-express',
    frontend: 'react',
    database: 'mongodb',
    auth: 'jwt',
    styling: 'tailwind'
  });
  const [generating, setGenerating] = useState(false);
  const [downloadUrl, setDownloadUrl] = useState('');

  const generateProject = async () => {
    setGenerating(true);
    try {
      const response = await axios.post('/api/generate', {
        prompt,
        config
      });
      setDownloadUrl(response.data.download_url);
    } catch (error) {
      console.error('Generation failed:', error);
    } finally {
      setGenerating(false);
    }
  };

  return (
    <div className="generator-container">
      <h1>AI Full-Stack Project Generator</h1>
      
      <div className="prompt-section">
        <textarea
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          placeholder="Describe your project: 'Build an e-commerce website with cart, admin dashboard, and JWT authentication'"
          rows={4}
        />
      </div>

      <div className="config-section">
        <h3>Configuration</h3>
        <div className="config-grid">
          <div>
            <label>Backend:</label>
            <select value={config.backend} onChange={(e) => setConfig({...config, backend: e.target.value})}>
              <option value="node-express">Node.js + Express</option>
              <option value="python-fastapi">Python + FastAPI</option>
              <option value="go-gin">Go + Gin</option>
            </select>
          </div>

          <div>
            <label>Frontend:</label>
            <select value={config.frontend} onChange={(e) => setConfig({...config, frontend: e.target.value})}>
              <option value="react">React</option>
              <option value="nextjs">Next.js</option>
              <option value="vue">Vue.js</option>
            </select>
          </div>

          <div>
            <label>Database:</label>
            <select value={config.database} onChange={(e) => setConfig({...config, database: e.target.value})}>
              <option value="mongodb">MongoDB</option>
              <option value="postgresql">PostgreSQL</option>
              <option value="mysql">MySQL</option>
            </select>
          </div>

          <div>
            <label>Authentication:</label>
            <select value={config.auth} onChange={(e) => setConfig({...config, auth: e.target.value})}>
              <option value="jwt">JWT</option>
              <option value="oauth">OAuth 2.0</option>
              <option value="session">Session-based</option>
            </select>
          </div>
        </div>
      </div>

      <button onClick={generateProject} disabled={generating || !prompt}>
        {generating ? 'Generating...' : 'Generate Project'}
      </button>

      {downloadUrl && (
        <div className="download-section">
          <a href={downloadUrl} download className="download-btn">
            Download Project ZIP
          </a>
          <div className="instructions">
            <h4>Getting Started:</h4>
            <code>
              1. Extract the ZIP file<br/>
              2. Run: cd backend && npm install<br/>
              3. Run: npm run dev<br/>
              4. Open new terminal: cd frontend && npm install<br/>
              5. Run: npm start
            </code>
          </div>
        </div>
      )}
    </div>
  );
};

export default ProjectGeneratorUI;