from flask import Flask, render_template, send_from_directory, jsonify, request

# Setting template_folder to '.' allows Flask to find index.html in the same directory
app = Flask(__name__, template_folder='.')

@app.route('/')
def index():
    # Serves the Single Page Application
    return render_template('index.html')

@app.route('/portal')
def portal():
    # Serves the User Registration and Self-Access Portal
    return render_template('portal.html')

# --- API Endpoints ---

@app.route('/api/v1/status', methods=['GET'])
def api_status():
    """Check the health and status of the backend system."""
    return jsonify({"status": "online", "version": "1.0.0"}), 200

@app.route('/api/v1/portal/submit', methods=['POST'])
def api_portal_submit():
    """Handles data submission from the registration portal."""
    data = request.get_json()
    # Here you would typically process data or save it to a database
    return jsonify({"message": "Data received successfully", "received": data}), 201

@app.route('/manifest.json')
def manifest():
    return send_from_directory('.', 'manifest.json')

@app.route('/sw.js')
def service_worker():
    # A slightly more descriptive placeholder that aids in PWA installation
    sw_code = """
    self.addEventListener('install', (e) => { self.skipWaiting(); });
    self.addEventListener('activate', (e) => { e.waitUntil(clients.claim()); });
    self.addEventListener('fetch', (e) => { });
    """
    return sw_code, 200, {'Content-Type': 'application/javascript'}

if __name__ == '__main__':
    # Set to debug=True for development
    app.run(host='0.0.0.0', port=5000, debug=True)
