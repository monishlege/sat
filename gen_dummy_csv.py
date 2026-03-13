
import pandas as pd
import numpy as np

def generate_dummy_data(filename="dummy_data.csv", n_samples=1000):
    weather_options = ["Clear", "Cloudy", "Light Rain", "Heavy Rain"]
    bands = ["L", "S", "C", "X"]
    
    data = []
    for _ in range(n_samples):
        weather = np.random.choice(weather_options)
        l_dbm = np.random.uniform(-90, -40)
        s_dbm = np.random.uniform(-90, -40)
        c_dbm = np.random.uniform(-90, -40)
        x_dbm = np.random.uniform(-90, -40)
        temp = np.random.uniform(15, 35)
        hum = np.random.uniform(30, 80)
        elev = np.random.uniform(10, 85)
        
        # Simple rule for best band
        best_band = np.random.choice(bands)
        
        data.append({
            "l_dbm": l_dbm,
            "s_dbm": s_dbm,
            "c_dbm": c_dbm,
            "x_dbm": x_dbm,
            "temperature": temp,
            "humidity": hum,
            "elevation_deg": elev,
            "weather": weather,
            "best_band": best_band
        })
    
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
    print(f"Generated {filename}")

if __name__ == "__main__":
    generate_dummy_data()
