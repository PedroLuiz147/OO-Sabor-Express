from modelos.cardapio.item_cardapio import ItemCardapio

class Prato(ItemCardapio): ##Herança de outra classe (metodos, itens)
    def __init__(self, nome, preco, descricao):
        super().__init__(nome, preco) ## super() chama o metodo construtor da classe pai 
        self.descricao = descricao
    
    def __str__(self):
        return self._nome
    
    def aplicar_desconto(self):
        self._preco -= (self._preco * 0.05)