from flask import Flask, request, jsonify
import os
app = Flask(__name__)

# Paths to your producer and consumer scripts
BASE_DIR = r"C:\Users\Nikhil Raman K\OneDrive\Documents\Raman_Py_Vscode\realtime_bigdata_pipeline"
PRODUCER_PATH = os.path.join(BASE_DIR, "stream_producer.py")
CONSUMER_PATH = os.path.join(BASE_DIR, "stream_consumer.py")

def run_script(script_path):
    """Runs a given Python script in a separate process."""
    subprocess.run(["python", script_path], check=True)

@app.route('/')
def home():
    return jsonify({"message": "Welcome to Nikhil Raman's Real-time Data Pipeline API 🚀"})

@app.route('/start_producer', methods=['GET'])
def start_producer():
    threading.Thread(target=run_script, args=(PRODUCER_PATH,)).start()
    return jsonify({"status": "Producer started "})

@app.route('/start_consumer', methods=['GET'])
def start_consumer():
    threading.Thread(target=run_script, args=(CONSUMER_PATH,)).start()
    return jsonify({"status": "Consumer started "})

@app.route('/status', methods=['GET'])
def status():
    return jsonify({"pipeline": "running", "developer": "Nikhil Raman"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)