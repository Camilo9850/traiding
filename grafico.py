# Página principal
@app.route('/')
def home():
	return '<h2>Bienvenido a tu API de TradingView</h2><p>Usa /data para obtener datos del gráfico.</p>'
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Ejemplo de datos para el gráfico
@app.route('/data')
def data():
	datos = [
		{"time": "2025-09-15", "value": 12},
		{"time": "2025-09-16", "value": 19},
		{"time": "2025-09-17", "value": 3},
		{"time": "2025-09-18", "value": 5}
	]
	return jsonify(datos)

if __name__ == '__main__':
	app.run(debug=True)
	#cd TradingView\Tradingview\TradingView\backend
	#python grafico.py
