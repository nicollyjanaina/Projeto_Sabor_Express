from dataclasses import dataclass

@dataclass
class Restaurante:
    nome: str
    categoria: str
    ativo: bool = False
    id: int = 0 #atribuido pelo repositório ao salvar

    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'nome': self.nome,
            'categoria':self.categoria,
            'ativo':self.ativo,
        }

    @staticmethod
    def from_dict(dados: dict) -> 'Restaurante':
        return Restaurante(
            id=dados['id'],
            nome=dados['nome'],
            categoria=dados['categoria'],
            ativo=dados['ativo'],
        )