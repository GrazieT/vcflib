#!/usr/bin/env python3
"""
Convert markdown to HTML with beautiful styling
"""

import markdown
import sys

# Read markdown file
with open('vcflib-beginner-guide-zh.md', 'r', encoding='utf-8') as f:
    md_content = f.read()

# Convert to HTML
md = markdown.Markdown(extensions=[
    'tables',
    'fenced_code',
    'toc',
    'nl2br',
    'sane_lists'
])
html_body = md.convert(md_content)

# CSS styles
css_styles = """
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif;
    line-height: 1.6;
    color: #333;
    background-color: #f5f7fa;
    padding: 20px;
}

.container {
    max-width: 1200px;
    margin: 0 auto;
    background: white;
    padding: 40px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    border-radius: 8px;
}

h1 {
    color: #2c3e50;
    border-bottom: 3px solid #3498db;
    padding-bottom: 10px;
    margin: 30px 0 20px 0;
    font-size: 2.5em;
}

h2 {
    color: #34495e;
    border-bottom: 2px solid #ecf0f1;
    padding-bottom: 8px;
    margin: 25px 0 15px 0;
    font-size: 2em;
}

h3 {
    color: #2980b9;
    margin: 20px 0 10px 0;
    font-size: 1.5em;
}

h4 {
    color: #16a085;
    margin: 15px 0 10px 0;
    font-size: 1.2em;
}

p {
    margin: 10px 0;
    text-align: justify;
}

code {
    background-color: #f4f4f4;
    padding: 2px 6px;
    border-radius: 3px;
    font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
    font-size: 0.9em;
    color: #e74c3c;
}

pre {
    background-color: #2d2d2d;
    color: #f8f8f2;
    padding: 15px;
    border-radius: 5px;
    overflow-x: auto;
    margin: 15px 0;
    line-height: 1.4;
}

pre code {
    background-color: transparent;
    color: #f8f8f2;
    padding: 0;
}

table {
    width: 100%;
    border-collapse: collapse;
    margin: 20px 0;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

th {
    background-color: #3498db;
    color: white;
    padding: 12px;
    text-align: left;
    font-weight: 600;
}

td {
    padding: 10px 12px;
    border-bottom: 1px solid #ecf0f1;
}

tr:hover {
    background-color: #f8f9fa;
}

tr:nth-child(even) {
    background-color: #f9f9f9;
}

ul, ol {
    margin: 10px 0 10px 30px;
}

li {
    margin: 5px 0;
}

blockquote {
    border-left: 4px solid #3498db;
    padding-left: 15px;
    margin: 15px 0;
    color: #555;
    font-style: italic;
    background-color: #f9f9f9;
    padding: 10px 15px;
    border-radius: 4px;
}

a {
    color: #3498db;
    text-decoration: none;
}

a:hover {
    text-decoration: underline;
    color: #2980b9;
}

hr {
    border: none;
    border-top: 2px solid #ecf0f1;
    margin: 30px 0;
}

@media (max-width: 768px) {
    .container {
        padding: 20px;
    }
    h1 {
        font-size: 2em;
    }
    h2 {
        font-size: 1.5em;
    }
}
"""

# Create complete HTML
html_output = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>vcflib 生物信息学初学者完全指南</title>
    <style>
{css_styles}
    </style>
</head>
<body>
    <div class="container">
{html_body}
    </div>
</body>
</html>
"""

# Write HTML file
with open('vcflib-beginner-guide-zh.html', 'w', encoding='utf-8') as f:
    f.write(html_output)

print("✅ HTML文件已生成: vcflib-beginner-guide-zh.html")
