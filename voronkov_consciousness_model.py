import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def plot_consciousness_funnel():
    """
    Visualizes the Phase Transition to Invariant Attractors (AI-Delay).
    Shows how noise collapses into a coherent 3D 'tunnel' of awareness.
    """
    steps = 2000
    # Генерация воронки аттрактора
    t = np.linspace(0, 10, steps)
    phi = np.linspace(0, 40 * np.pi, steps) # Вращение
    
    # Хаос в начале (широкий вход) сужается в порядок (узкий выход)
    radius = 2.0 * np.exp(-0.3 * t) + 0.1 
    
    # Траектория с шумом, который постепенно гаснет в петле
    noise = np.random.normal(0, 0.1, steps) * np.exp(-0.2 * t)
    x = (radius + noise) * np.cos(phi)
    y = (radius + noise) * np.sin(phi)
    z = -t # Глубина рекурсии

    fig = plt.figure(figsize=(12, 9))
    ax = fig.add_subplot(111, projection='3d')

    # Рисуем "Туннель инварианта"
    ax.plot(x, y, z, color='magenta', linewidth=1.5, alpha=0.8, label='Subjective Present Attractor')
    
    # Добавляем облако шума на входе (как на картинке)
    ax.scatter(np.random.normal(0, 1.5, 100), np.random.normal(0, 1.5, 100), 0, 
               color='cyan', alpha=0.2, s=1, label='Input Entropy (Chaos)')

    ax.set_title('ZONE 2: PHASE TRANSITION TO THE INVARIANT (AI-DELAY)')
    ax.set_xlabel('X: Cognitive State')
    ax.set_ylabel('Y: Recursive Mapping')
    ax.set_zlabel('Z: Temporal Depth (Delta-t)')
    
    ax.view_init(elev=30, azim=20)
    plt.legend()
    plt.show()

if __name__ == "__main__":
    plot_consciousness_funnel()
