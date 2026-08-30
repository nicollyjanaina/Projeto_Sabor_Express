from db.in_memory.repository import InMemoryRepository
from use_cases.create_restaurant import CreateRestaurantUseCase
from use_cases.get_restaurant import ListRestaurantsUseCase
from use_cases.update_restaurant import UpdateRestaurantUseCase, ToggleRestaurantStatusUseCase
from use_cases.delete_restaurant import DeleteRestaurantUseCase
import cli
import sys

def main() -> None:
    sys.stdout.reconfigure(encoding='utf-8')
    repository = InMemoryRepository()

    cli.configurar(
        create_use_case=CreateRestaurantUseCase(repository),
        list_use_case=ListRestaurantsUseCase(repository),
        toggle_use_case=ToggleRestaurantStatusUseCase(repository),
        update_use_case=UpdateRestaurantUseCase(repository),
        delete_use_case=DeleteRestaurantUseCase(repository),
    )
    cli.iniciar_menu()


if __name__ == '__main__':
    main()