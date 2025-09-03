import matplotlib.pyplot as plt
from water_distribution import WaterDistributionSystem

def visualize_distribution(system):
    floors = list(range(1, system.num_floors + 1))
    water_levels = [system.water_level_per_floor[floor] for floor in floors]
    pressures = [system.pressure_per_floor[floor] for floor in floors]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

    # Water Level Distribution
    ax1.bar(floors, water_levels, color='blue', alpha=0.6)
    ax1.set_title('Water Level Distribution')
    ax1.set_xlabel('Floor')
    ax1.set_ylabel('Water Level (L)')

    # Pressure Distribution
    ax2.bar(floors, pressures, color='red', alpha=0.6)
    ax2.set_title('Pressure Distribution')
    ax2.set_xlabel('Floor')
    ax2.set_ylabel('Pressure (bar)')

    plt.tight_layout()                                                                     
    plt.show()

def main():
    # Initialize system with 5 floors and 1000L tank capacity
    system = WaterDistributionSystem(5, 1000)
    
    # Distribute water
    system.distribute_water()
    
    # Visualize the distribution
    visualize_distribution(system)

if __name__ == "__main__":
    main()