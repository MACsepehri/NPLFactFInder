from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

_model = None


def get_model():
    """Lazily instantiate the NPL model on first request."""
    global _model
    if _model is None:
        from v1.model import NPL
        _model = NPL()
    return _model


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/predict', methods=['POST'])
def predict():
    """Return top-k facts relevant to the user's input text."""
    data = request.get_json(silent=True) or {}
    interests = (data.get('interests') or '').strip()

    if not interests:
        return jsonify({'error': 'Empty input'}), 400

    try:
        top_k = int(data.get('top_k', 5))
        results = get_model().predict(interests, top_k=top_k)
        return jsonify({'results': results})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/random', methods=['POST'])
def random_fact():
    """Return a single random fact from the top-k relevant ones."""
    data = request.get_json(silent=True) or {}
    interests = (data.get('interests') or '').strip()

    if not interests:
        return jsonify({'error': 'Empty input'}), 400

    try:
        top_k = int(data.get('top_k', 5))
        result = get_model().random_fact(interests, top_k=top_k)
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)
