pedidos = [
    {"id": 1, "produto": "Notebook", "quantidade": 1, "preco": 2500},
    {"id": 2, "produto": "Mouse", "quantidade": 2, "preco": 50},
    {"id": 3, "produto": "Teclado", "quantidade": 1, "preco": 120},
    {"id": 0, "produto": "Outros", "quantidade": 0, "preco": 0},  # Remover (-4)
    {"id": 4, "produto": "Monitor", "quantidade": 1, "preco": 800},
    {"id": 0, "produto": "Outros", "quantidade": 0, "preco": 0},  # Remover (-2)
    {"id": 5, "produto": "Webcam", "quantidade": 3, "preco": 150}
]

print('Informações dos Pedidos')
print('=' * 23)

pedidos.pop(-4)
pedidos.pop(-2)
for pedido in pedidos:
    print(pedido)

print('=' * 23)
pedidos_index = int(input('Informe o index do pedido desejado: '))
todos_pedidos = pedidos[pedidos_index - 1]
print(f'Pedido index {pedidos_index}: {todos_pedidos['produto']} = {todos_pedidos['quantidade']}x - R${todos_pedidos['preco']}. Total: R${todos_pedidos['quantidade']* todos_pedidos['preco']}')