## Nome = String
## Categoria = String
## Ativo = Boolean
from modelos.avaliacao import Avaliacao # Importa a classe Avaliação do arquivo avaliacao.py
from modelos.cardapio.item_cardapio import ItemCardapio

class Restaurante:
    restaurantes = []
##init é o metodo construtor
    def __init__(self, nome, categoria):
        self._nome = nome.title()
        self._categoria = categoria.upper()
        self._ativo = False ## _ativo é um atributo privado
        self._avaliacao = []
        self._cardapio = []
        Restaurante.restaurantes.append(self)
    ## __str__ é o método que mostra os atributos da classe
    def __str__(self):
        return f'Restaurante: {self._nome} | Categoria: {self._categoria}'
    ## Metodo criado por meios próprios
    @classmethod ## Indica metodo da classe.
    def listar_restaurantes(cls):
        print(f"{'Nome do Restaurante'.ljust(25)} | {'Categoria'.ljust(25)} | {'Avaliação'.ljust(25)} |{'Status'}")
        for restaurante in cls.restaurantes:
            print(f'{restaurante._nome.ljust(25)} | {restaurante._categoria.ljust(25)} | {str(restaurante.media_avaliacoes).ljust(25)} |{restaurante.ativo}')

## self é convenção para referenciar o objeto atual no Python.
    @property ##modificação da leitura do atributo ativo 
    def ativo(self):
        return '✅' if self._ativo else '❎'
    
    def alternar_estado(self):
        self._ativo = not self._ativo

    def receber_avaliacao(self, cliente, nota):
        if 0 < nota <= 10:
            nota/2 
            avaliacao = Avaliacao(cliente, nota)
            self._avaliacao.append(avaliacao)

# Para mostrar as avaliações recebidas podemos criar um método que liste as avaliações
    @property 
    def media_avaliacoes(self):
        if not self._avaliacao: # Se o restaurante não tiver avaliações
            return '-'
        soma_das_notas = sum(avaliacao._nota for avaliacao in self._avaliacao) # Soma todas as notas das avaliações
        quantidade_de_notas = len(self._avaliacao) # Conta a quantidade de avaliações
        media = round(soma_das_notas / quantidade_de_notas, 1) # Calcula a média
        return media
    
    def adicionar_no_cardapio(self, item):
        if isinstance(item, ItemCardapio): # Verifica se o item é uma instância de ItemCardapio ou suas subclasses
            self._cardapio.append(item)

    @property
    def exibir_cardapio(self):
       print(f'Cardapio do Restaurante {self._nome}:\n')
       for i,item in enumerate(self._cardapio, start = 1):
            if hasattr(item, 'descricao'):
               mensagem_prato = f'{i}. Nome:{item._nome} | Preço: R${item._preco:.2f} |  Descrição: {item.descricao}'
               print(mensagem_prato)
            else:
               mensagem_bebida = f'{i}. Nome:{item._nome} | Preço: R${item._preco:.2f} | Tamanho: {item.tamanho}'
               print(mensagem_bebida)
            