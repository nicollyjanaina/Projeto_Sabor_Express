from typing import Optional

from domain.entities import Restaurante
from db.in_memory.repository import InMemoryRepository
from use_cases.create_restaurant import RestauranteJaExisteError

class UpdateRestaurantUseCase:
    def __init__(self, repository: InMemoryRepository):
        self.repository = repository

    def execute(
            self,
            nome_atual: str, 
            novo_nome: Optional[str] = None,
            nova_categoria: Optional[str] = None,
    )-> Optional[Restaurante]:
            restaurante = self.repository.buscar_por_nome(nome_atual)
            if restaurante is None:
                return None

            if novo_nome and novo_nome.strip():
                  conflito = self.repository.buscar_por_nome(novo_nome)
                  if conflito and conflito.id != restaurante.id:
                        raise RestauranteJaExisteError(f'Já existe um restaurante chamado "{novo_nome}"')
                  restaurante.nome = novo_nome.strip()

            if nova_categoria and nova_categoria.strip():
                  restaurante.categoria = nova_categoria.strip()

            return restaurante

class ToggleRestaurantStatusUseCase:
     def __init__(self, repository: InMemoryRepository):
        self.repository = repository
 
     def execute(self, nome: str) -> Optional[Restaurante]:
        restaurante = self.repository.buscar_por_nome(nome)
        if restaurante is None:
            return None
        restaurante.ativo = not restaurante.ativo
        return restaurante
    