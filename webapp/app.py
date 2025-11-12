# webapp/app.py
import os
import sys
from pathlib import Path
from flask import Flask, render_template, send_file

# === Ensure project root is on sys.path so we can import src modules ===
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

# === Import custom modules ===
from src import load_and_preprocess as loader
from src import simulate as sim
from src import plot as plotter

# === Flask app ===
app = Flask(__name__, template_folder='templates')

# Path output figure
REPORT_PATH = ROOT / "reports" / "figure_simulation.png"

# === Routes ===
@app.route('/')
def index():
    try:
        # Run pipeline: preprocess -> simulate -> plot
        loader.load_and_preprocess()  # writes output/preprocessed.csv
        sim.simulate(tau=3600.0, beta=0.08, control_mode='step')
        plotter.plot_results()
    except Exception as e:
        # for debug: show simple error message (in production, log)
        return f"<h2>Pipeline error:</h2><pre>{e}</pre>", 500

    return render_template('index.html', plot_url='/figure')

@app.route('/figure')
def figure():
    if not REPORT_PATH.exists():
        return "Figure not found. Run the pipeline first.", 404
    return send_file(REPORT_PATH, mimetype='image/png')

# === Run locally ===
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
