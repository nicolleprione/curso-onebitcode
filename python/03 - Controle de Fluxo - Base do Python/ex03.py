produtos = [
    {"nome": "Mouse", "preco": 50},
    {"nome": "Teclado", "preco": 150},
    {"nome": "Monitor", "preco": 300},
    {"nome": "Webcam", "preco": 80},
    {"nome": "Mousepad", "preco": 30}
]

for produto in produtos:
    if produto['preco'] < 100:
        print(f'- {produto['nome']}: R$ {produto['preco']} (com imposto: R$ {produto["preco"] + (produto["preco"] * 0.10)})')