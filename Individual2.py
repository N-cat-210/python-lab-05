import sys

s_n = input("Введите количество исходных записей n: ").strip()
if s_n.startswith("+"):
    s_n = s_n[1:]
if not s_n.isdigit():
    print("Ошибка: n должно быть целым неотрицательным числом.")
    sys.exit(1)
n = int(s_n)

groups = {}
for i in range(1, n + 1):
    group_name = input(f"Запись {i} (группа): ").strip()
    if not group_name:
        print("Ошибка: пустая строка недопустима, запись пропущена.")
        continue
    groups[group_name] = groups.get(group_name, 0) + 1

s_k = input("Введите порог k: ").strip()
if s_k.startswith("+"):
    s_k = s_k[1:]
if not s_k.isdigit():
    print("Ошибка: порог k должен быть целым неотрицательным числом.")
    sys.exit(1)
k = int(s_k)

selected_groups = {
    grp: count for grp, count in groups.items() if count < k
}

sorted_groups = {grp: groups[grp] for grp in sorted(groups)}
print(f"Накопленный словарь: {sorted_groups}")

if not selected_groups:
    print("Результат отбора: Совпадений нет")
else:
    sorted_selected = {grp: selected_groups[grp] for grp in sorted(selected_groups)}
    print(f"Результат отбора (посещений < {k}): {sorted_selected}")

if not groups:
    print("Среднее число посещений на представленную группу: Нет данных")
else:
    average = sum(groups.values()) / len(groups)
    print(f"Среднее число посещений на представленную группу: {average:.2f}")