from dataclasses import dataclass

@dataclass
class Restaurante:
    nome: str
    categoria: str
    ativo: bool = False
    id: int = 0
    