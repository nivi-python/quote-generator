from flask import Flask, render_template, jsonify
import requests
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('quotes.db')
    conn.execute('CREATE TABLE IF NOT EXISTS history (id INTEGER PRIMARY KEY, quote TEXT, author TEXT)')
    conn.close()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get-quote')
def get_quote():
    try:
        res = requests.get('https://api.quotable.io/random', timeout=5)
        data = res.json()
        quote = data['content']
        author = data['author']
    except:
        quote = "Believe in yourself!"
        author = "Nivi"

    conn = sqlite3.connect('quotes.db')
    conn.execute('INSERT INTO history (quote, author) VALUES (?, ?)', (quote, author))
    conn.commit()
    conn.close()
    return jsonify({'quote': quote, 'author': author})

@app.route('/history')
def history():
    conn = sqlite3.connect('quotes.db')
    rows = conn.execute('SELECT quote, author FROM history ORDER BY id DESC LIMIT 10').fetchall()
    conn.close()
    return jsonify([{'quote': r[0], 'author': r[1]} for r in rows])

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
