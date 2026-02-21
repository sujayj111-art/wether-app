from flask import Flask, render_template, request, jsonify
import weather

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get_weather', methods=['POST'])
def get_weather():
    data = request.get_json()
    city = data.get('city', 'Jaipur')
    result = weather.get_weather_data(city)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
