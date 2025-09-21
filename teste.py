import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=-23.55&longitude=-46.63&current_weather=true"

resposta = requests.get(url)

if resposta.status_code == 200:
    dados = resposta.json()
    clima = dados["current_weather"]
    print("Temperatura:", clima["temperature"], "°C")
    print("Velocidade do vento:", clima["windspeed"], "km/h")
else:
    print("Erro ao acessar a API:", resposta.status_code)
