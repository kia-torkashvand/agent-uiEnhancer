# How to Use the UI Enhancement Agent - Simple Guide

## 🎯 What You Need

1. **Your project markdown file** (e.g., `project.md`) - A summary of your React project
2. **Your React project files** (optional but recommended) - ZIP them up
3. **OpenAI API Key** - Get from https://platform.openai.com/api-keys

## 📝 Step-by-Step Usage

### Option 1: Command Line (Easiest for Getting JSON)

This is the **fastest way** to get your JSON output:

```bash
# 1. Install dependencies
pip install openai requests python-dotenv

# 2. Set your API key
export OPENAI_API_KEY="sk-your-key-here"

# 3. Run the agent
python -m ui_agent.run -m your-project.md -p ./your-react-project

# The agent will output JSON to the console!
```

**Example:**
```bash
# If you have a markdown file and a React project folder
python -m ui_agent.run -m project.md -p ./my-react-app

# If you only have a markdown file (no React files)
mkdir empty-project
python -m ui_agent.run -m project.md -p ./empty-project
```

The JSON output will be printed to your terminal and looks like:
```json
[
  {
    "type": "file",
    "path": "src/App.jsx",
    "lang": "javascript-jsx",
    "content": "import React from 'react';\n..."
  }
]
```

### Option 2: Python Script (Most Control)

Create a file called `enhance.py`:

```python
from ui_agent import UIEnhancementAgent
import json

# Initialize agent
agent = UIEnhancementAgent(api_key="sk-your-key-here")

# Run enhancement
result = agent.enhance_project(
    markdown_path="project.md",
    project_path="./my-react-app"  # or empty folder if no files
)

# Get the JSON
enhanced_files = result['enhanced_files']

# Print JSON
print(json.dumps(enhanced_files, indent=2))

# Or save to file
with open('output.json', 'w') as f:
    json.dump(enhanced_files, f, indent=2)

print(f"✅ Enhanced {len(enhanced_files)} files!")
print("📄 JSON saved to output.json")
```

Run it:
```bash
python enhance.py
```

### Option 3: Web Interface (Visual but needs server)

**Currently the web interface is just a demo UI.** To make it work, you need to:

1. **Use the command line instead** (Options 1 or 2 above) - Much simpler!

OR

2. **Set up a backend server** (more complex):
   - I can create a Flask API server for you
   - This requires running a Python server
   - The web UI would then call the server

## 🚀 Quick Example Walkthrough

Let's say you have this markdown file (`project.md`):

```markdown
# E-Commerce Product Gallery

A modern shopping experience with product browsing and cart.

## Features
- Product grid with filters
- Shopping cart
- Checkout flow
```

### Getting Your JSON:

**Method 1 - Command Line:**
```bash
# Set API key
export OPENAI_API_KEY="sk-..."

# Create empty folder for project files (if you don't have React files)
mkdir temp-project

# Run agent
python -m ui_agent.run -m project.md -p ./temp-project
```

**Method 2 - Python Script:**
```python
from ui_agent import UIEnhancementAgent
import json

agent = UIEnhancementAgent(api_key="sk-your-api-key")

result = agent.enhance_project(
    markdown_path="project.md",
    project_path="./temp-project"
)

# Print the JSON
print(json.dumps(result['enhanced_files'], indent=2))

# Save to file
with open('enhanced.json', 'w') as f:
    json.dump(result['enhanced_files'], f, indent=2)
```

## 📋 What the Agent Does

1. **Reads your markdown** → Extracts topic ("E-Commerce Product Gallery")
2. **Scans your React files** → Finds components (if you provided them)
3. **Researches UI patterns** → Finds e-commerce design patterns
4. **Calls OpenAI** → Generates enhanced React components
5. **Returns JSON** → Array of file objects with enhanced code

## 🎨 JSON Output Format

You'll get an array like this:

```json
[
  {
    "type": "file",
    "path": "src/components/ProductCard.jsx",
    "lang": "javascript-jsx",
    "content": "import React from 'react';\nimport { motion } from 'framer-motion';\n\nexport const ProductCard = ({ product }) => {\n  return (\n    <motion.div\n      whileHover={{ scale: 1.05 }}\n      className=\"bg-white rounded-xl shadow-lg p-6\"\n    >\n      <img src={product.image} />\n      <h3 className=\"text-xl font-bold\">{product.name}</h3>\n      <p className=\"text-gray-600\">${product.price}</p>\n    </motion.div>\n  );\n};"
  },
  {
    "type": "file",
    "path": "src/App.jsx",
    "lang": "javascript-jsx",
    "content": "..."
  }
]
```

## 🛠️ Troubleshooting

**"OpenAI API key not found"**
```bash
export OPENAI_API_KEY="sk-your-key"
# or pass it directly:
python -m ui_agent.run -m project.md -p . -k sk-your-key
```

**"Project directory not found"**
```bash
# Create an empty folder if you only have markdown
mkdir my-project
python -m ui_agent.run -m project.md -p ./my-project
```

**"Module not found"**
```bash
# Install dependencies
pip install openai requests python-dotenv
```

## 💡 Pro Tips

1. **Test with dry run first** (no API call, just shows what will be sent):
   ```bash
   python -m ui_agent.run -m project.md -p . --dry-run
   ```

2. **Save output to file**:
   ```bash
   python -m ui_agent.run -m project.md -p . > output.json
   ```

3. **Use verbose mode** to see progress:
   ```bash
   python -m ui_agent.run -m project.md -p . -v
   ```

## 📞 Need the Web Interface to Work?

The web interface in `web/index.html` is currently a visual demo. To make it fully functional, I can:

1. Create a Flask backend API
2. Set up file upload handling
3. Connect it to the agent
4. Return JSON to the browser

**Would you like me to create the backend server to make the web UI work?**

Otherwise, **use the command line (Option 1)** - it's the simplest and fastest way to get your JSON output!
