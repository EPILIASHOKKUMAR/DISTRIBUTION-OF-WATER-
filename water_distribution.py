from flask import Flask, render_template, jsonify, request
import json

class WaterDistributionSystem:
    def __init__(self, num_floors, tank_capacity):
        self.num_floors = num_floors
        self.tank_capacity = tank_capacity
        self.pressure_per_floor = {}
        self.water_level_per_floor = {}
        self.main_tank_level = tank_capacity
        self.is_distributing = False
        self.pipe_status = {floor: 'active' for floor in range(1, num_floors + 1)}

    def calculate_pressure(self, floor):
        # Calculate pressure based on height (higher floors need more pressure)
        base_pressure = 1.0
        height_factor = (self.num_floors - floor + 1) * 0.2
        pressure = base_pressure + height_factor + (self.main_tank_level / self.tank_capacity)
        return round(pressure, 2)

    def distribute_water(self):
        if self.main_tank_level <= 0:
            self.pipe_status = {floor: 'inactive' for floor in range(1, self.num_floors + 1)}
            return False

        water_per_floor = self.main_tank_level / self.num_floors
        self.is_distributing = True
        
        for floor in range(1, self.num_floors + 1):
            self.water_level_per_floor[floor] = water_per_floor
            self.pressure_per_floor[floor] = self.calculate_pressure(floor)
            self.pipe_status[floor] = 'active'

        return True

    def get_distribution_data(self):
        return {
            'main_tank_level': self.main_tank_level,
            'floors': [
                {
                    'floor': floor,
                    'water_level': self.water_level_per_floor.get(floor, 0),
                    'pressure': self.pressure_per_floor.get(floor, 0),
                    'pipe_status': self.pipe_status.get(floor, 'inactive')
                }
                for floor in range(1, self.num_floors + 1)
            ]
        }

    def set_tank_level(self, level):
        self.main_tank_level = min(float(level), self.tank_capacity)
        self.distribute_water()

app = Flask(__name__)
system = WaterDistributionSystem(5, 10000)  # Changed tank capacity to 10000

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get_data')
def get_data():
    return jsonify(system.get_distribution_data())

@app.route('/update_tank', methods=['POST'])
def update_tank():
    try:
        data = request.get_json()
        if data is None:
            return jsonify({
                "success": False,
                "message": "Invalid JSON data"
            }), 400
            
        new_level = float(data.get('level', 0))
        if 0 <= new_level <= 10000:  # Updated validation limit to 10000
            system.set_tank_level(new_level)
            return jsonify({
                "success": True,
                "message": f"Tank level updated to {new_level}L"
            })
        else:
            return jsonify({
                "success": False,
                "message": "Water level must be between 0 and 10000 liters"  # Updated error message
            }), 400
    except (ValueError, TypeError) as e:
        return jsonify({
            "success": False,
            "message": f"Invalid water level value: {str(e)}"
        }), 400

if __name__ == "__main__":
    app.run(host='localhost', debug=True, port=3000)