from flask import Flask, request, jsonify, render_template
import pandas as pd
from scoring import compute_scores
 
app = Flask(__name__)
supplier_df = pd.read_csv('supplier_data.csv')
 
@app.route('/')
def home():
    return render_template('index.html')
 
@app.route('/api/rank', methods=['GET'])
def rank_suppliers():
    scored = compute_scores(supplier_df)
    return jsonify(scored[['SupplierID', 'CompositeScore', 'Rank']].to_dict(orient='records'))
 
@app.route('/api/score', methods=['POST'])
def score_supplier():
    data = request.get_json()
    # Score a single new supplier record against the existing normalization range
    combined = pd.concat([supplier_df, pd.DataFrame([data])], ignore_index=True)
    scored = compute_scores(combined)
    result = scored.iloc[-1][['CompositeScore', 'Rank']].to_dict()
    return jsonify(result)
 
if __name__ == '__main__':
    app.run(debug=True)
