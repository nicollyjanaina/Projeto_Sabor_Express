from db.in_memory.repository import InMemoryRepository


class DeleteRestaurantUseCase:
    def __init__(self, repository: InMemoryRepository):
        self.repository = repository

    def execute(self, nome: str) -> bool:
        restaurante = self.repository.buscar_por_nome(nome)
        if restaurante is None:
            return False
        return self.repository.remover(restaurante.id)