from flask import Flask, render_template, send_from_directory

app = Flask(__name__)

@app.route('/assets/<path:filename>')
def serve_assets(filename):
    return send_from_directory('static', filename)

@app.route('/')
def home():
    # Defaulting to index-2.html as index.html seems missing, or maybe it's the intended default.
    # We can change this later.
    return render_template('index-2.html')

@app.route('/<path:filename>')
def serve_static_html(filename):
    if not filename.endswith('.html'):
        filename += '.html'
    return render_template(filename)

if __name__ == '__main__':
    app.run(debug=True)
