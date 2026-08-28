# Restaurante CLI — documentação do projeto

Sistema de linha de comando pra cadastrar, listar, atualizar e remover
restaurantes, guardando tudo em memória (uma lista Python, sem banco de
dados de verdade).

## Como rodar

```bash
python3 main.py
```

Os dados existem só enquanto o programa está aberto. Ao fechar (opção 6
do menu), tudo é perdido — é assim de propósito nessa fase do projeto.

## Estrutura de pastas

```
domain/entities.py          → o que É um restaurante (nome, categoria, ativo, id)
db/in_memory/repository.py  → onde os restaurantes ficam guardados (lista em RAM)
use_cases/                  → uma ação do CRUD por arquivo
cli.py                      → menu, prints, inputs (tudo que o usuário vê)
main.py                     → junta as peças e liga o programa
```

Cada camada só conhece a camada logo abaixo dela:

```
main.py → cli.py → use_cases/ → db/in_memory/repository.py → domain/entities.py
```

## O CRUD, arquivo por arquivo

| Ação | Arquivo | Classe | Regra de negócio aplicada |
|---|---|---|---|
| Create | `use_cases/create_restaurant.py` | `CreateRestaurantUseCase` | bloqueia nome/categoria vazios e nomes duplicados |
| Read (listar) | `use_cases/get_restaurant.py` | `ListRestaurantsUseCase` | nenhuma — sempre devolve tudo |
| Read (buscar 1) | `use_cases/get_restaurant.py` | `GetRestaurantUseCase` | nenhuma — devolve `None` se não achar |
| Update (dados) | `use_cases/update_restaurant.py` | `UpdateRestaurantUseCase` | bloqueia renomear pra um nome já usado por outro restaurante |
| Update (status) | `use_cases/update_restaurant.py` | `ToggleRestaurantStatusUseCase` | nenhuma — só inverte `ativo` |
| Delete | `use_cases/delete_restaurant.py` | `DeleteRestaurantUseCase` | nenhuma — remove se achar pelo nome |

## Linha do tempo das decisões (por que o projeto é do jeito que é)

1. **Versão inicial**: tudo num arquivo só, lista global de dicionários,
   sem `delete`, sem editar campos, dados perdidos ao fechar.

2. **Separação em camadas**: quebramos em `models` (entidade),
   `repository` (persistência), `service`/`use_cases` (regras) e `cli`
   (apresentação). Motivo: `cli.py` não devia saber *como* os dados são
   validados ou guardados — só devia pedir e mostrar.

3. **Tentativa com interface abstrata** (`RestauranteRepositoryInterface`):
   testamos o padrão de Clean Architecture, onde `use_cases` dependem só
   de um "contrato" (`ABC` + `@abstractmethod`), não da implementação
   concreta. Isso permite trocar `InMemoryRepository` por outra coisa
   (JSON, banco) sem mexer nos `use_cases`.

4. **Decisão de simplificar**: removemos a interface. Motivo: pra um
   projeto simples e ainda em fase de aprender CRUD básico, a interface
   era complexidade sem benefício imediato (princípio **YAGNI** — *You
   Aren't Gonna Need It*, não construa abstração pra um problema que
   você ainda não tem). Os `use_cases` hoje importam
   `InMemoryRepository` diretamente. Se um dia trocarmos a forma de
   guardar dados, a interface pode voltar — nesse ponto o motivo dela
   vai fazer sentido na prática.

5. **Injeção de dependência**: mantivemos esse conceito mesmo sem a
   interface. Cada `use_case` **recebe** o repositório pronto no
   `__init__`, em vez de criar um sozinho. Isso é decidido uma única vez,
   no `main.py`, e a mesma instância de `InMemoryRepository` é
   compartilhada entre todos os use cases — por isso cadastrar um
   restaurante numa opção do menu aparece na listagem de outra.

## Conceitos-chave, resumidos

- **Repositório**: a "gaveta" que sabe guardar/buscar/remover dados. Só
  ele sabe que os dados vivem numa lista Python.
- **Use case**: uma classe por ação, com um método `execute()`. É onde
  moram as regras de negócio (o que pode e o que não pode).
- **Injeção de dependência**: em vez de uma classe criar o que precisa
  sozinha, ela recebe pronto de fora (no `__init__`). Quem decide o que
  entregar é sempre o `main.py`.
- **Erro customizado** (`RestauranteJaExisteError`): criado pra
  distinguir "erro esperado de regra de negócio" (deve virar mensagem
  amigável pro usuário) de "bug de verdade" (deve aparecer no terminal
  pra ser corrigido).

## Próximos passos possíveis

- Testes automatizados com `pytest`, usando um repositório fake
- Persistência de verdade (JSON ou SQLite) no lugar da lista em memória
- Reintroduzir a interface abstrata, se/quando trocar a forma de guardar dados