from flask import Flask, jsonify
import random
import csv

app = Flask(__name__)

def get_random_message():
    with open('messages.csv', newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        messages = [row[0] for row in reader if row]
    return random.choice(messages)

@app.route('/api/message', methods=['GET'])
def message():
    return jsonify({'message': get_random_message()})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
