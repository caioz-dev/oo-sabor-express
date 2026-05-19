from modelos.restaurante import Restaurante
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.prato import Prato

restaurante_praca = Restaurante('praça', 'Gourmet')
bebida_suco = Bebida('Suco de Laranja', 5.0, 'grande')
bebida_suco.aplicar_desconto()
prato_pizza = Prato('Pizza de calabresa', 25.0, 'Pizza de calabresa com borda recheada de catupiry')
prato_pizza.aplicar_desconto()
restaurante_praca.adicionar_item_cardapio(bebida_suco)
restaurante_praca.adicionar_item_cardapio(prato_pizza)


def main():
    restaurante_praca.exibir_cardapio

if __name__ == '__main__':
    main()