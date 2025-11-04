from flask import Flask, request, render_template_string, send_file

app = Flask(__name__, static_folder='resources')

@app.route('/compra', methods=['POST'])
def compra():
    # Extract form data
    fields = [
        'patron', 'title1', 'author', 'isbn', 'year', 'publish', 'edition', 'where', 'count', 'other'
    ]
    data = {field: request.form.get(field, '') for field in fields}
    # Simple confirmation page
    html = '''
    <h2>Solicitud recibida</h2>
    <ul>
    {% for key, value in data.items() %}
      <li><strong>{{ key }}:</strong> {{ value }}</li>
    {% endfor %}
    </ul>
    <a href="/">Volver</a>
    '''
    return render_template_string(html, data=data)

@app.route('/')
def index():
    return send_file('sugerencia.html')

if __name__ == '__main__':
    app.run(debug=True)
