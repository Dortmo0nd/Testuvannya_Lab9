import ast
import networkx as nx
from matplotlib import pyplot as plt

# Відкриваємо файл з нашою функцією
with open("auth.py", "r", encoding="utf-8") as f:
    code = f.read()

tree = ast.parse(code)
func = tree.body[0]  # беремо першу функцію у файлі

G = nx.DiGraph()
prev = []
counter = 0

# Проходимося по всіх інструкціях у тілі функції
for stmt in func.body:
    label = ast.unparse(stmt)
    node = f"n{counter}"
    G.add_node(node, label=label)

    for p in prev:
        G.add_edge(p, node)

    prev = [node]
    counter += 1

# Знаходимо всі шляхи від початку до кінця
paths = list(nx.all_simple_paths(G, source="n0", target=prev[0]))

print("Шляхи виконання (all_simple_paths):")
for path in paths:
    print(path)

# Зберігаємо граф у форматі DOT
nx.nx_pydot.write_dot(G, "cfg.dot")

# Розрахунок цикломатичної складності
M = G.number_of_edges() - G.number_of_nodes() + 2
print("Цикломатична складність:", M)