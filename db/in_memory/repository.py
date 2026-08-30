from typing import List, Optional

from domain.entities import Restaurante

class InMemoryRepository():
    def __init__(self):
        self.list: List[Restaurante] = []
        self.proximo_id = 1

    def adicionar(self, restaurante: Restaurante) -> Restaurante:
        restaurante.id = self.proximo_id 
        self.proximo_id += 1
        self.list.append(restaurante) 
        return restaurante 

    def listar_todos(self) -> List[Restaurante]:
        return self.list 
        
    def buscar_por_nome(self, nome: str) -> Optional[Restaurante]:
        nome_normalizado = nome.strip().lower()
        return next(
            (r for r in self.list if r.nome.strip().lower() == nome_normalizado),
            None,
        )    
    def buscar_por_id(self, id_: int) -> Optional[Restaurante]:
        return next((r for r in self.list if r.id == id_), None)

    def remover(self, id_: int) -> bool:
        restaurante = self.buscar_por_id(id_)
        if restaurante is None:
            return False
        self.list.remove(restaurante)
        return True
