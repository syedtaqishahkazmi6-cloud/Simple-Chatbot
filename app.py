from flask import Flask, render_template, request, jsonify
import pandas as pd

app = Flask(__name__)

# Load chatbot data from CSV
df = pd.read_csv('chat_data.csv')

# Function to match user input with intent patterns
def get_response(user_input):
    user_input = user_input.lower()
    for _, row in df.iterrows():
        if row['intent_pattern'].lower() in user_input:
            return row['response']
    return "Sorry, I didn't understand that. Try asking about a specific sensor."

# Route for homepage
@app.route('/')
def home():
    return render_template('index.html')

# Route for chatbot interaction
@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.form['message']
    response = get_response(user_input)
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)