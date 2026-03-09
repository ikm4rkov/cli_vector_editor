'''Интрефейс, дает команды scene/manager.py
Скрипт принимает команды: create <shape>, delete <id>, list'''
from scene.manager import ShapeManager
from shapes.point import Point
from shapes.segment import Segment
from shapes.circle import Circle
from shapes.square import Square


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

                manager.delete(int(command[1]))

            elif command[0] == "create":

                shape = command[1]

                if shape == "point":

                    x, y = map(float, command[2:4])
                    manager.add(Point(x, y))

                elif shape == "segment":

                    x1, y1, x2, y2 = map(float, command[2:6])
                    manager.add(Segment(x1, y1, x2, y2))

                elif shape == "circle":

                    x, y, r = map(float, command[2:5])
                    manager.add(Circle(x, y, r))

                elif shape == "square":

                    x, y, s = map(float, command[2:5])
                    manager.add(Square(x, y, s)) # s - сторона квадрата

                else:
                    print("Unknown shape")

            else:
                print("Unknown command")

        except Exception as e:
            print("Error:", e)