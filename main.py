import requests
import json
from datetime import datetime

API_KEY = "63132369fd6c8f0a2bd783ca5ef19245"
HISTORICO = "projeto-2/historico_clima.json"

def buscar_clima(cidade):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={cidade}&appid={API_KEY}&units=metric&lang=pt_br"
    r = requests.get(url)
    r.raise_for_status()
    dados = r.json()
    return {
        "cidade": cidade,
        "temperatura": dados["main"]["temp"],
        "descricao": dados["weather"][0]["description"],
        "umidade": dados["main"]["humidity"],
        "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

def salvar_historico(dados):
    with open(HISTORICO, "a", encoding="utf-8") as f:
        f.write(json.dumps(dados, ensure_ascii=False) + "\n")

def main():
    cidade = input("Digite o nome da cidade: ")
    try:
        clima = buscar_clima(cidade)
        print(f"{clima['cidade']} - {clima['data']}")
        print(f"🌡 {clima['temperatura']}°C | {clima['descricao'].capitalize()} | 💧 {clima['umidade']}%")
        salvar_historico(clima)
    except requests.exceptions.RequestException as e:
        print("Erro ao buscar clima", e)

if __name__ == "__main__":
    main()