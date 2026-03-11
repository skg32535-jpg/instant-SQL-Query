import os
from flask import Flask, request, jsonify, render_template_string

from db_utils import DatabaseManager
from ai_handler import AIQueryGenerator
from security import SQLValidator

app = Flask(__name__)

db_path = os.environ.get("SQLITE_PATH", "example.db")
db = DatabaseManager(db_path)
ai_generator = AIQueryGenerator(api_key=os.environ.get("AI_API_KEY", ""))


@app.route("/")
def index():
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>SQL Query Generator</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 50px auto;
                background-color: #f5f5f5;
            }
            .container {
                background-color: white;
                padding: 20px;
                border-radius: 8px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            }
            h1 {
                color: #333;
            }
            .form-group {
                margin: 20px 0;
            }
            label {
                display: block;
                margin-bottom: 8px;
                color: #555;
                font-weight: bold;
            }
            textarea {
                width: 100%;
                padding: 10px;
                border: 1px solid #ddd;
                border-radius: 4px;
                font-family: monospace;
                height: 100px;
                box-sizing: border-box;
            }
            button {
                background-color: #4CAF50;
                color: white;
                padding: 10px 20px;
                border: none;
                border-radius: 4px;
                cursor: pointer;
                font-size: 14px;
            }
            button:hover {
                background-color: #45a049;
            }
            .result {
                margin-top: 20px;
                padding: 10px;
                background-color: #f9f9f9;
                border: 1px solid #ddd;
                border-radius: 4px;
                display: none;
            }
            .result.show {
                display: block;
            }
            .error {
                color: red;
            }
            .success {
                color: green;
            }
            pre {
                background-color: #f0f0f0;
                padding: 10px;
                border-radius: 4px;
                overflow-x: auto;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>SQL Query Generator</h1>
            <p>Enter a natural language description of the query you want to generate.</p>
            
            <div class="form-group">
                <label for="prompt">Query Description:</label>
                <textarea id="prompt" placeholder="e.g., Get all users from the users table who are active"></textarea>
            </div>
            
            <button onclick="generateQuery()">Generate SQL</button>
            
            <div id="result" class="result">
                <h3>Generated SQL:</h3>
                <pre id="sqlOutput"></pre>
            </div>
            
            <div style="margin-top: 30px; padding-top: 20px; border-top: 1px solid #ddd;">
                <h3>Database Schema</h3>
                <button onclick="loadSchema()">Load Schema</button>
                <pre id="schemaOutput" style="display: none; margin-top: 10px;"></pre>
            </div>
        </div>
        
        <script>
            function generateQuery() {
                const prompt = document.getElementById('prompt').value;
                if (!prompt) {
                    alert('Please enter a query description');
                    return;
                }
                
                fetch('/query', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ prompt: prompt })
                })
                .then(response => response.json())
                .then(data => {
                    const resultDiv = document.getElementById('result');
                    const sqlOutput = document.getElementById('sqlOutput');
                    if (data.error) {
                        sqlOutput.textContent = 'Error: ' + data.error;
                        sqlOutput.className = 'error';
                    } else {
                        sqlOutput.textContent = data.sql;
                        sqlOutput.className = 'success';
                    }
                    resultDiv.classList.add('show');
                })
                .catch(error => {
                    document.getElementById('result').classList.add('show');
                    document.getElementById('sqlOutput').textContent = 'Error: ' + error;
                    document.getElementById('sqlOutput').className = 'error';
                });
            }
            
            function loadSchema() {
                fetch('/schema')
                .then(response => response.json())
                .then(data => {
                    const schemaOutput = document.getElementById('schemaOutput');
                    schemaOutput.textContent = JSON.stringify(data, null, 2);
                    schemaOutput.style.display = 'block';
                })
                .catch(error => {
                    alert('Error loading schema: ' + error);
                });
            }
        </script>
    </body>
    </html>
    """
    return render_template_string(html_content)


@app.route("/schema")
def schema():
    tables = {}
    for tbl in db.get_tables():
        tables[tbl] = db.get_columns(tbl)
    return jsonify(tables)


@app.route("/query", methods=["POST"])
def query():
    data = request.json
    prompt = data.get("prompt", "")
    if not prompt:
        return jsonify({"error": "Prompt is required"}), 400

    schema_info = {}
    for tbl in db.get_tables():
        schema_info[tbl] = db.get_columns(tbl)

    sql = ai_generator.generate_sql(prompt, schema_info)
    if not SQLValidator.is_safe_query(sql):
        return jsonify({"error": "Generated SQL failed safety checks."}), 400

    return jsonify({"sql": sql})


if __name__ == "__main__":
    app.run(debug=True, threaded=False)
