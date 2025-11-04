# Simple Flask Server for sugerencia.html

## How to Run

1. Install dependencies from `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the server:
   ```bash
   python app.py
   ```
3. Open your browser and go to `http://localhost:5000/`
4. Set the form in `sugerencia.html` to POST to `http://localhost:5000/compra` for local testing.

## Notes
- The server will display a confirmation page with all submitted form data.
- For production, remove `debug=True` in `app.py`.
