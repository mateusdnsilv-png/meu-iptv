from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

# Simulação de banco de dados de canais
channels = [
    {"id": 1, "name": "Canal Exemplo 1", "url": "http://exemplo.com/stream1.m3u8", "category": "Entretenimento"},
    {"id": 2, "name": "Canal Exemplo 2", "url": "http://exemplo.com/stream2.m3u8", "category": "Esportes"}
]

@app.route('/api/channels', methods=['GET'])
def get_channels():
    return jsonify(channels)

@app.route('/api/m3u', methods=['GET'])
def generate_m3u():
    m3u_content = "#EXTM3U\n"
    for channel in channels:
        m3u_content += f'#EXTINF:-1 tvg-id="{channel["id"]}" group-title="{channel["category"]}",{channel["name"]}\n'
        m3u_content += f'{channel["url"]}\n'
    return m3u_content, 200, {'Content-Type': 'text/plain'}

if __name__ == '__main__':
    app.run(debug=True, port=5000)
