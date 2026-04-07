from flask import Flask, render_template, jsonify
import requests
import time
import hashlib
import hmac
import json
from dotenv import load_dotenv
import os

app = Flask(__name__)

load_dotenv()

# --- 🔐 CONFIGURAÇÕES (Suas credenciais funcionais) ---
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
DEVICE_ID = os.getenv("DEVICE_ID")
ENDPOINT = os.getenv("ENDPOINT")

def get_access_token():
    """Busca um token de acesso válido na Tuya"""
    t = str(int(time.time() * 1000))
    path = "/v1.0/token?grant_type=1"
    
    # Assinatura específica para Token (sem o campo access_token no message)
    content_sha256 = hashlib.sha256("".encode("utf-8")).hexdigest()
    string_to_sign = f"GET\n{content_sha256}\n\n{path}"
    message = CLIENT_ID + t + string_to_sign
    
    sign = hmac.new(CLIENT_SECRET.encode("utf-8"), message.encode("utf-8"), hashlib.sha256).hexdigest().upper()
    
    headers = {"client_id": CLIENT_ID, "sign": sign, "t": t, "sign_method": "HMAC-SHA256"}
    res = requests.get(ENDPOINT + path, headers=headers).json()
    return res.get("result", {}).get("access_token")

def get_sensor_data():
    """Executa sua lógica funcional de busca de propriedades"""
    token = get_access_token()
    if not token:
        return {"error": "Falha ao obter access_token"}

    path = f"/v2.0/cloud/thing/{DEVICE_ID}/shadow/properties"
    t = str(int(time.time() * 1000))
    content_sha256 = hashlib.sha256("".encode("utf-8")).hexdigest()

    string_to_sign = f"GET\n{content_sha256}\n\n{path}"
    message = CLIENT_ID + token + t + string_to_sign

    sign = hmac.new(CLIENT_SECRET.encode("utf-8"), message.encode("utf-8"), hashlib.sha256).hexdigest().upper()

    headers = {
        "sign_method": "HMAC-SHA256",
        "client_id": CLIENT_ID,
        "t": t,
        "Content-Type": "application/json",
        "sign": sign,
        "access_token": token
    }

    response = requests.get(ENDPOINT + path, headers=headers)
    data = response.json()

    if not data.get("success"):
        return {"error": data.get("msg", "Erro na API")}

    # Sua lógica de conversão e tratamento
    props_list = data.get("result", {}).get("properties", [])
    props = {item["code"]: item["value"] for item in props_list}

    return {
        "temperatura": props.get("temp_current", 0) / 10,
        "umidade": props.get("humidity_value", 0),
        "co2": props.get("co2_value", 0),
        "pm1": props.get("pm1", 0),
        "pm25": props.get("pm25_value", 0),
        "pm10": props.get("pm10", 0),
        "voc": props.get("voc_value", "N/A")/1000,
        "ch2o": props.get("ch2o_value", "N/A")/1000,
        "bateria": f"{props.get('battery_percentage')}% ({props.get('battery_state')})",
        "qualidade": props.get("air_quality_index", "N/A")
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/sensor')
def api_sensor():
    dados = get_sensor_data()
    return jsonify(dados)

if __name__ == '__main__':
    # Debug ligado para facilitar o desenvolvimento
    app.run(debug=True, port=5000)