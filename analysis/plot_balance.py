import matplotlib.pyplot as plt
import numpy as np

def plot_heatmap(results):
    hps = sorted(set(r["enemy_hp"] for r in results))
    damages = sorted(set(r["enemy_damage"] for r in results))

    win_map = np.zeros((len(hps), len(damages)))

    for r in results:
        i = hps.index(r["enemy_hp"])
        j = damages.index(r["enemy_damage"])
        win_map[i, j] = r["win_rate"]

    plt.imshow(win_map, cmap="coolwarm", origin="lower")
    plt.xticks(range(len(damages)), damages)
    plt.yticks(range(len(hps)), hps)
    plt.xlabel("Enemy Damage")
    plt.ylabel("Enemy HP")
    plt.colorbar(label="Win Rate")
    plt.title("Balance Win Rate Heatmap")
    plt.show()
