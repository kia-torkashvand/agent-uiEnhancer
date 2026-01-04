import os
import sys

# Set API key if needed
# os.environ['OPENAI_API_KEY'] = 'sk-your-key-here'

print("Starting server...")
print("Open browser to: http://localhost:5000")
print("Press Ctrl+C to stop")
print("")

# Import and run server
from server import app
app.run(debug=True, host='0.0.0.0', port=5000)