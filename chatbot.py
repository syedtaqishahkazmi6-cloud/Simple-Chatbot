import pandas as pd

# Load chatbot data
df = pd.read_csv('chat_data.csv')

def get_response(user_input):
    user_input = user_input.lower()
    for _, row in df.iterrows():
        if row['intent_pattern'].lower() in user_input:
            return row['response']
    return "Sorry, I didn't understand that. Try asking about a specific sensor."