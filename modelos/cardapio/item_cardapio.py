from abc import ABC, abstractmethod # Importa ABC e abstractmethod para criar uma classe abstrata

class ItemCardapio(ABC): # Todas as classes que herdam de ItemCardapio devem implementar os métodos abstratos
    def __init__(self, nome, preco):
        self._nome = nome
        self._preco = preco

    @abstractmethod
    def aplicar_desconto(self):
        pass # Método abstrato que deve ser implementado nas subclasses