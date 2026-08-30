from domain.entities import Restaurante
from db.in_memory.repository import InMemoryRepository

class RestauranteJaExisteError(Exception):
    pass

class CreateRestaurantUseCase:
    def __init__(self, repository: InMemoryRepository):
        self.repository =   repository

    def execute(self, nome: str, categoria: str) -> Restaurante:
        nome = nome.strip()
        categoria = categoria.strip()

        if not nome or not categoria:
            raise ValueError ('Nome e categoria não podem ficar em branco')

        if self.repository.buscar_por_nome(nome):
            raise RestauranteJaExisteError(f'Já existe um restaurante chamado "{nome}"')
        novo_restaurante = Restaurante (nome=nome, categoria=categoria, ativo=False)
        return self.repository.adicionar(novo_restaurante)    