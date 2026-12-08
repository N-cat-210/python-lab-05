flights = []
print("Команды: add, list, select ПУНКТ, help, exit")

while True:
    parts = input("Команда: ").strip().split(maxsplit=1)
    if not parts:
        continue
    command = parts[0].casefold()

    if command == "exit" and len(parts) == 1:
        break

    elif command == "add" and len(parts) == 1:
        destination = input("Пункт назначения: ").strip()
        flight = input("Номер рейса: ").strip()
        aircraft = input("Тип самолёта: ").strip()

        if not destination or not aircraft or not flight.isdigit() or int(flight) <= 0:
            print("Ошибка: заполните поля и проверьте номер рейса")
            continue

        record = {
            "destination": destination,
            "flight": flight,
            "aircraft": aircraft,
        }
        flights.append(record)
        flights.sort(key=lambda item: int(item["flight"]))
        print("Запись добавлена")

    elif command == "list" and len(parts) == 1:
        if not flights:
            print("Список рейсов пуст")
            continue
        print(f"{'№':>3} | {'Пункт назначения':<25} | {'Рейс':<10} | Тип самолёта")
        for number, item in enumerate(flights, start=1):
            print(
                f"{number:>3} | {item['destination']:<25} | "
                f"{item['flight']:<10} | {item['aircraft']}"
            )

    elif command == "select" and len(parts) == 2:
        target = parts[1].strip()
        if not flights:
            print("Список рейсов пуст")
            continue
        selected = [
            item for item in flights
            if item["destination"].casefold() == target.casefold()
        ]
        if not selected:
            print("Рейсы в указанный пункт не найдены")
        else:
            for item in selected:
                print(f"{item['flight']}: {item['aircraft']}")

    elif command == "help" and len(parts) == 1:
        print("add - добавить рейс")
        print("list - вывести записи по номеру рейса")
        print("select ПУНКТ - рейсы в указанный пункт назначения")
        print("exit - завершить программу")

    else:
        print("Неизвестная команда или неверное число аргументов")