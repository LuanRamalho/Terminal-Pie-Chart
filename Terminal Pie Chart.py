from math import pi, sin, cos, atan2
from colorama import init, Fore

# Inicializa a colorama para Windows
init(autoreset=True)

data = [5, 3, 2]
labels = ["A", "B", "C"]
total = sum(data)

# Cores (você pode trocar se quiser)
colors = [Fore.RED, Fore.GREEN, Fore.BLUE]

# Definir ângulos acumulados de cada setor (0 a 2π)
angles = []
start = 0
for v in data:
    angle = (v / total) * 2 * pi
    angles.append((start, start + angle))
    start += angle

# Desenhar a pizza em ASCII
radius = 10  # tamanho da pizza
for y in range(-radius, radius + 1):
    line = ""
    for x in range(-2 * radius, 2 * radius + 1):
        distance = (x / 2) ** 2 + y ** 2
        if distance <= radius ** 2:
            angle = atan2(y, x / 2)
            if angle < 0:
                angle += 2 * pi
            for i, (a, b) in enumerate(angles):
                if a <= angle < b:
                    line += colors[i] + "█"
                    break
        else:
            line += " "
    print(line)

# Legenda
for i, v in enumerate(data):
    percent = v / total * 100
    print(f"{colors[i]}{labels[i]}: {percent:.1f}%")

input()