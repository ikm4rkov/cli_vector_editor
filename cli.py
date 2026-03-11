'''Интрефейс, дает команды scene/manager.py
Скрипт принимает команды: create <shape>, delete <id>, list, export <path>, import <path>, exit'''

from pathlib import Path

from scene.manager import ShapeManager

from shapes.point import Point
from shapes.segment import Segment
from shapes.circle import Circle
from shapes.square import Square
from shapes.oval import Oval
from shapes.rectangle import Rectangle


PARAMETERS_NUMBER = {
    "point": 2,
    "segment": 4,
    "circle": 3,
    "square": 3,
    "oval": 4,
    "rectangle": 4,
}


def run_cli() -> None:

    manager = ShapeManager()

    while True:

        command = input(">> ").split()

        if not command:
            continue

        try:

            if command[0] == "exit":
                break

            elif command[0] == "list":

                for line in manager.list():
                    print(line)

            elif command[0] == "delete":

                if len(command) != 2:
                    print("Usage: delete <id>")
                    continue

                manager.delete(int(command[1]))

            elif command[0] == "export":

                if len(command) != 2:
                    print("Usage: export <path>")
                    continue

                path = Path(command[1])

                # проверка прав записи
                if path.exists() and not path.is_file():
                    print("Invalid export path")
                    continue

                manager.export_list(path)

            elif command[0] == "import":

                if len(command) != 2:
                    print("Usage: import <path>")
                    continue

                path = Path(command[1])

                if not path.exists():
                    print("File does not exist")
                    continue

                manager.import_list(path)

            elif command[0] == "create":

                if len(command) < 2:
                    print("Usage: create <shape>")
                    continue

                shape = command[1]

                if shape not in PARAMETERS_NUMBER:
                    print("Unknown shape")
                    continue

                expected = PARAMETERS_NUMBER[shape]

                if len(command) != expected + 2:
                    print(f"Wrong values number. Expected {expected}")
                    continue

                values = list(map(float, command[2:]))

                if shape == "point":
                    manager.add(Point(*values))

                elif shape == "segment":
                    manager.add(Segment(*values))

                elif shape == "circle":
                    manager.add(Circle(*values))

                elif shape == "square":
                    manager.add(Square(*values))

                elif shape == "oval":
                    manager.add(Oval(*values))

                elif shape == "rectangle":
                    manager.add(Rectangle(*values))

            else:
                print("Unknown command")

        except (ValueError, IndexError) as e:
            print("Error:", e)