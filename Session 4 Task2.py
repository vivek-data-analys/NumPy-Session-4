import numpy as np 

distance_km = np.random.rand(500) * 24 + 1 
wait_min = np.random.randint(0,16,500)

sugar_level = np.random.randint(0,4,500)

fare_inr = ( 20 + 12 * distance_km + 1.5 * wait_min) * 1.1 ** sugar_level

driver_pay = fare_inr - fare_inr / 5

zone = distance_km // 5

Km_in_zone = distance_km % 5 


print(f"fare inr:",fare_inr[:5])
print(f"driver pay:",driver_pay[:5])
print(f"zone:",zone[:5])
print(f"km in zone:",Km_in_zone[:5])