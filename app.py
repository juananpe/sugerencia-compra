from flask import Flask, request, render_template_string

app = Flask(__name__)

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
    return '<h2>Servidor Flask para la sugerencia de adquisición</h2>'

if __name__ == '__main__':
    app.run(debug=True)
