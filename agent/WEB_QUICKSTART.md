# 🚀 Quick Start - Web Interface

## Use the Web Interface in 3 Steps

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `openai` - For calling OpenAI API
- `flask` - Web server
- `flask-cors` - API access from browser

### Step 2: Start the Server

```bash
# Option A: Set API key in environment (recommended)
export OPENAI_API_KEY="sk-your-key-here"
python server.py

# Option B: Provide API key in web interface
python server.py
```

You'll see:
```
╔══════════════════════════════════════════════════════════╗
║          UI Enhancement Agent - Web Server               ║
║                                                          ║
║  Server running on: http://localhost:5000                ║
╚══════════════════════════════════════════════════════════╝
```

### Step 3: Use the Interface

1. **Open your browser** → http://localhost:5000

2. **Paste your markdown** in the text area:
   ```markdown
   # My E-Commerce App
   
   A modern shopping platform with product browsing and cart.
   ```

3. **Add API key** (if not in environment):
   - Get from https://platform.openai.com/api-keys
   - Paste into "OpenAI API Key" field

4. **Click "✨ Enhance UI/UX"**

5. **Get your JSON!**
   - Click "💾 Download JSON" to save
   - Click "👁️ View JSON" to preview

## 📋 Example Usage

### Your Markdown File:
```markdown
# Task Management Dashboard

A productivity app for managing tasks and projects.

## Features
- Kanban board with drag & drop
- Team collaboration
- Analytics dashboard
```

### What You Get (JSON):
```json
[
  {
    "type": "file",
    "path": "src/components/TaskBoard.jsx",
    "lang": "javascript-jsx",
    "content": "import React from 'react';\nimport { motion } from 'framer-motion';\n\nexport const TaskBoard = () => {\n  return (\n    <motion.div\n      className=\"grid grid-cols-3 gap-6 p-8\"\n      initial={{ opacity: 0 }}\n      animate={{ opacity: 1 }}\n    >\n      {/* Enhanced UI code here */}\n    </motion.div>\n  );\n};"
  }
]
```

## 🎯 What Happens When You Click "Enhance"

```
Your Markdown
     ↓
Flask Server (server.py)
     ↓
UI Enhancement Agent (ui_agent/)
     ↓
OpenAI API
     ↓
Enhanced React Components (JSON)
     ↓
Your Browser
```

## 🛠️ Troubleshooting

### "Connection Failed" or "API server not detected"

**Solution**: Server isn't running. Start it:
```bash
python server.py
```

### "OpenAI API key required"

**Solution**: Set your API key:
```bash
# In terminal:
export OPENAI_API_KEY="sk-..."
python server.py

# OR paste it in the web interface
```

### "Module not found: ui_agent"

**Solution**: Make sure you're in the right directory:
```bash
cd ui-enhancement-agent
python server.py
```

### Port 5000 already in use

**Solution**: Change the port in `server.py`:
```python
app.run(debug=True, host='0.0.0.0', port=8000)  # Use 8000 instead
```

Then open: http://localhost:8000

## 💡 Tips

### Tip 1: Keep the Server Running
Leave the terminal with `python server.py` running while you use the web interface.

### Tip 2: Test Without API Call
Want to see what will be sent without using API credits?
```bash
curl -X POST http://localhost:5000/api/preview \
  -H "Content-Type: application/json" \
  -d '{"markdown":"# My App\nA cool app"}'
```

### Tip 3: Save Your API Key
Add to `.env` file:
```bash
echo "OPENAI_API_KEY=sk-your-key" > .env
```

Then the server will load it automatically!

### Tip 4: View Server Logs
The terminal running `server.py` shows what's happening:
- Requests received
- Errors encountered
- API calls made

## 📊 What The Agent Returns

The JSON has this structure:
```json
{
  "success": true,
  "metadata": {
    "topic": "Your Project Title",
    "description": "Your project description"
  },
  "enhanced_files": [
    {
      "type": "file",
      "path": "src/App.jsx",
      "lang": "javascript-jsx",
      "content": "// Full enhanced React code here"
    }
  ],
  "file_count": 5
}
```

## 🎨 Features of the Web Interface

- ✨ **Real-time Progress** - See each step as it happens
- 💾 **Download JSON** - Save enhanced files instantly
- 👁️ **Preview JSON** - View in browser before downloading
- 🎯 **Error Handling** - Clear error messages if something goes wrong
- 🌙 **Dark Theme** - Beautiful gradient design with animations

## 🚦 Next Steps

Once you have your JSON:

1. **Extract the code** from each `content` field
2. **Create the files** in your React project
3. **Install dependencies**:
   ```bash
   npm install framer-motion
   # Tailwind CSS should already be set up
   ```
4. **Test your enhanced UI!**

---

**Need Help?** Check `USAGE_GUIDE.md` for command-line alternative if the web interface isn't working.
