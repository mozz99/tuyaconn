# 🌬️ Tuya Air Quality Dashboard

Este projeto consiste em uma interface web desenvolvida com Flask para monitoramento em tempo real de sensores de qualidade do ar da plataforma Tuya (Smart Life). O sistema consome dados via API Cloud da Tuya e exibe métricas de temperatura, umidade, CO2, material particulado (PM) e compostos químicos (TVOC/HCOH).

---

## 🚀 Funcionalidades

- 🔐 **Autenticação Dinâmica**  
  Geração de `sign` HMAC-SHA256 e gestão de `access_token` via API v2.0 da Tuya.

- 🧪 **Monitoramento Químico**  
  Leitura de TVOC e HCOH com tratamento de escala.

- 💻 **Interface Responsiva**  
  Dashboard construído com Bootstrap 5.

- ⚡ **Atualização Assíncrona**  
  Uso de Fetch API no JavaScript para atualizar dados sem recarregar a página.

---

## 🛠️ Tecnologias Utilizadas

- **Backend:** Python 3.10+, Flask, Requests  
- **Frontend:** HTML5, JavaScript (ES6), Bootstrap 5  
- **Hardware:** Detector de Qualidade do Ar Tuya (Wi-Fi)

---

## 📋 Pré-requisitos

Antes de começar, você precisará das suas credenciais do Tuya IoT Platform:

- Client ID (Access ID)  
- Client Secret (Access Secret)  
- Device ID do seu sensor  

---

## 🔧 Instalação e Execução

### 1. Clone o repositório

```bash
git clone https://github.com/mozz99/tuya-air-monitor.git
cd tuya-air-monitor

pip install flask requests

CLIENT_ID = "seu_client_id"
CLIENT_SECRET = "seu_client_secret"
DEVICE_ID = "seu_device_id"

python app.py

http://127.0.0.1:5000


📊 Estrutura de Dados

O dashboard processa e exibe:

🌡️ Clima
Temperatura (°C)
Umidade (%)
🫁 Gases
CO2 (ppm)
TVOC (mg/m³)
HCOH (mg/m³)
🌫️ Partículas
PM1.0 (µg/m³)
PM2.5 (µg/m³)
PM10 (µg/m³)
📌 Observações
O access_token da Tuya expira periodicamente — implemente renovação automática para produção.
Certifique-se de que o dispositivo está online no app Smart Life.
Os valores podem variar conforme o modelo do sensor.

📄 Licença
Este projeto é de uso livre para fins educacionais e pessoais.