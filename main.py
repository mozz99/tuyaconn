import requests
import time
import hashlib
import hmac
from dotenv import load_dotenv
import os

load_dotenv()

# 🔐 CREDENCIAIS (substitua pelo seu client_secret)
client_id = os.getenv("CLIENT_ID")
client_secret = os.getenv("CLIENT_SECRET")
access_token = os.getenv("ACCESS_TOKEN")
device_id = os.getenv("DEVICE_ID")


# 📡 ENDPOINT
path = f"/v2.0/cloud/thing/{device_id}/shadow/properties"
url = "https://openapi.tuyaus.com" + path

# ⏱️ TIMESTAMP ATUAL
t = str(int(time.time() * 1000))

# 🔐 HASH DO BODY (GET = vazio)
body = ""
content_sha256 = hashlib.sha256(body.encode("utf-8")).hexdigest()

# 🧠 STRING PARA ASSINATURA
string_to_sign = "\n".join([
    "GET",
    content_sha256,
    "",
    path
])

# 🔑 GERAR SIGN
message = client_id + access_token + t + string_to_sign

sign = hmac.new(
    client_secret.encode("utf-8"),
    message.encode("utf-8"),
    hashlib.sha256
).hexdigest().upper()

# 📨 HEADERS
headers = {
    "sign_method": "HMAC-SHA256",
    "client_id": client_id,
    "t": t,
    "Content-Type": "application/json",
    "sign": sign,
    "access_token": access_token
}

# 🚀 REQUISIÇÃO
response = requests.get(url, headers=headers)

print("Status code:", response.status_code)

try:
    data = response.json()
except:
    print("Erro ao converter resposta")
    print(response.text)
    exit()

# ❌ VERIFICA ERRO DA API
if not data.get("success"):
    print("\nErro da API:")
    print(data)
    exit()

# 🔄 CONVERTER PARA DICIONÁRIO
props_list = data.get("result", {}).get("properties", [])
props = {item["code"]: item["value"] for item in props_list}

# 📊 TRATAMENTO DOS DADOS
temperatura = props.get("temp_current", 0) / 10
umidade = props.get("humidity_value", 0)
co2 = props.get("co2_value", 0)

pm1 = props.get("pm1", 0)
pm25 = props.get("pm25_value", 0)
pm10 = props.get("pm10", 0)

# 🖥️ SAÍDA ORGANIZADA
print("\n===== DADOS DO SENSOR =====")
print(f"🌡️ Temperatura: {temperatura:.1f} °C")
print(f"💧 Umidade: {umidade} %")
print(f"🫁 CO2: {co2} ppm")

print("\n--- Qualidade do Ar (Partículas) ---")
print(f"PM1.0: {pm1} µg/m³")
print(f"PM2.5: {pm25} µg/m³")
print(f"PM10: {pm10} µg/m³")

print("\n--- Outros ---")
print(f"🏭 VOC: {props.get('voc_value')}")
print(f"🧪 CH2O: {props.get('ch2o_value')}")
print(f"🔋 Bateria: {props.get('battery_percentage')}% ({props.get('battery_state')})")
print(f"📊 Qualidade do ar: {props.get('air_quality_index')}")