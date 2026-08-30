from typing import List, Optional

from domain.entities import Restaurante
from db.in_memory.repository import InMemoryRepository

class ListRestaurantsUseCase:
    def __init__(self, repository: InMemoryRepository):
        self.repository = repository

    def execute(self) -> List[Restaurante]:
        return self.repository.listar_todos()

class GetRestaurantCase: 
    def __init__(self, repository: InMemoryRepository):
        self.repository = repository

    def execute(self, nome: str) -> Optional[Restaurante]:
        return self.repository.buscar_por_nome(nome)       