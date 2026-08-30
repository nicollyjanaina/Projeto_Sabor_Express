import json
from pathlib import Path
from typing import List, Optional

from models.models import Restaurante

class RestauranteRepository:
    """
    Reponsável só por ler e gravar restaurantes em disco.
    Nenhuma regra de negocio deve morar aqui- só CRUD bruto.
    """

    def __init__(self, caminho_arquivo: str = 'dados/restaurantes.json'):
        self.caminho_arquivo = Path(caminho_arquivo)
        self.caminho_arquivo.parent.mkdir(parents=True, exist_ok=True)
        self._restaurantes: List[Restaurante] = []
        self._proximo_id = 1
        self._carregar()

    def _carregar(self) -> None:
        if not self.caminho_arquivo.exists():
            return
        with open(self.caminho_arquivo, encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
        self._restaurantes = [Restaurante.from_dict(d) for d in dados]
        if self._restaurantes:
            self._proximo_id = max(r.id for r in self._restaurantes) + 1