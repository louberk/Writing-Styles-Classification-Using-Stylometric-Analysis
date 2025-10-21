import base64

# Read and encode images
with open('ElbowCurve.png', 'rb') as f:
    elbow_b64 = base64.b64encode(f.read()).decode('utf-8')

with open('Results.png', 'rb') as f:
    results_b64 = base64.b64encode(f.read()).decode('utf-8')

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Writing Styles Classification Results</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
        }}
        .container {{
            background: white;
            border-radius: 12px;
            padding: 40px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #667eea;
            text-align: center;
            margin-bottom: 10px;
        }}
        .subtitle {{
            text-align: center;
            color: #666;
            margin-bottom: 30px;
            font-size: 1.1em;
        }}
        .section {{
            margin: 30px 0;
        }}
        .section h2 {{
            color: #764ba2;
            border-bottom: 2px solid #667eea;
            padding-bottom: 10px;
        }}
        .labels {{
            background: #f7f7f7;
            padding: 20px;
            border-radius: 8px;
            border-left: 4px solid #667eea;
            font-family: 'Courier New', monospace;
            overflow-x: auto;
        }}
        .label-row {{
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin: 10px 0;
        }}
        .label {{
            padding: 4px 12px;
            border-radius: 4px;
            font-weight: bold;
            font-size: 14px;
        }}
        .label-0 {{
            background: #ff6b6b;
            color: white;
        }}
        .label-1 {{
            background: #51cf66;
            color: white;
        }}
        .image-container {{
            margin: 20px 0;
            text-align: center;
        }}
        .image-container img {{
            max-width: 100%;
            height: auto;
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }}
        .interpretation {{
            background: #e8f4f8;
            padding: 20px;
            border-radius: 8px;
            border-left: 4px solid #51cf66;
            margin: 20px 0;
        }}
        .interpretation h3 {{
            margin-top: 0;
            color: #2c7a7b;
        }}
        .stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }}
        .stat-card {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
        }}
        .stat-value {{
            font-size: 2.5em;
            font-weight: bold;
            margin: 10px 0;
        }}
        .stat-label {{
            font-size: 0.9em;
            opacity: 0.9;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Writing Styles Classification Results</h1>
        <p class="subtitle">Identifying Different Writing Styles Using Stylometric Analysis</p>

        <div class="stats">
            <div class="stat-card">
                <div class="stat-label">Total Chunks</div>
                <div class="stat-value">51</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Clusters Identified</div>
                <div class="stat-value">2</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Features Analyzed</div>
                <div class="stat-value">20</div>
            </div>
        </div>

        <div class="section">
            <h2>Cluster Labels</h2>
            <div class="labels">
                <p><strong>Chunk assignments:</strong></p>
                <div class="label-row">
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-0">0</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                    <span class="label label-1">1</span>
                </div>
            </div>
        </div>

        <div class="section">
            <h2>Elbow Method Analysis</h2>
            <p>The Elbow Method helps determine the optimal number of clusters by plotting the Sum of Squared Errors (SSE) against different values of K. The "elbow" point indicates where adding more clusters provides diminishing returns.</p>
            <div class="image-container">
                <img src="data:image/png;base64,{elbow_b64}" alt="Elbow Curve">
            </div>
            <div class="interpretation">
                <h3>Key Finding</h3>
                <p>The elbow curve shows a clear bend at <strong>K=2</strong>, indicating that the document contains <strong>2 distinct writing styles</strong>. Beyond K=2, the SSE decreases more gradually, suggesting that additional clusters don't significantly improve the model.</p>
            </div>
        </div>

        <div class="section">
            <h2>Cluster Visualization</h2>
            <p>Using Principal Component Analysis (PCA), the 20-dimensional feature vectors are reduced to 2 dimensions for visualization. Each point represents a text chunk, colored by its assigned cluster.</p>
            <div class="image-container">
                <img src="data:image/png;base64,{results_b64}" alt="Cluster Results">
            </div>
            <div class="interpretation">
                <h3>Interpretation</h3>
                <ul>
                    <li><strong style="color: #ff6b6b;">Red Cluster (0):</strong> Chunks 0-33 - Children's Story Style
                        <ul>
                            <li>Characterized by simpler vocabulary, shorter words, and narrative structure</li>
                            <li>Higher readability scores (easier to read)</li>
                            <li>More casual and conversational tone</li>
                        </ul>
                    </li>
                    <li><strong style="color: #51cf66;">Green Cluster (1):</strong> Chunks 34-50 - Academic/Research Paper Style
                        <ul>
                            <li>Complex vocabulary with technical terminology</li>
                            <li>Longer sentences and more formal structure</li>
                            <li>Lower readability scores (more advanced)</li>
                            <li>Higher vocabulary richness and diversity</li>
                        </ul>
                    </li>
                </ul>
                <p><strong>The clear separation between clusters confirms that the system successfully identified two distinct writing styles!</strong></p>
            </div>
        </div>

        <div class="section">
            <h2>Stylometric Features Used</h2>
            <p>The classification is based on 20 linguistic features across three categories:</p>

            <h3>Lexical Features (7)</h3>
            <ul>
                <li>Average Word Length</li>
                <li>Average Sentence Length (by characters)</li>
                <li>Average Sentence Length (by words)</li>
                <li>Special Character Count</li>
                <li>Average Syllables per Word</li>
                <li>Functional Words Count</li>
                <li>Punctuation Count</li>
            </ul>

            <h3>Vocabulary Richness Features (8)</h3>
            <ul>
                <li>Type-Token Ratio</li>
                <li>Hapax Legomenon</li>
                <li>Honore's R Measure</li>
                <li>Hapax Dislegomenon</li>
                <li>Sichel's Measure</li>
                <li>Yule's Characteristic K</li>
                <li>Simpson's Index</li>
                <li>Brunet's Measure W</li>
                <li>Shannon Entropy</li>
            </ul>

            <h3>Readability Features (5)</h3>
            <ul>
                <li>Flesch Reading Ease</li>
                <li>Flesch-Kincaid Grade Level</li>
                <li>Dale-Chall Readability Formula</li>
                <li>Gunning Fog Index</li>
            </ul>
        </div>
    </div>
</body>
</html>
"""

with open('report.html', 'w') as f:
    f.write(html_content)

print("Report generated successfully!")
