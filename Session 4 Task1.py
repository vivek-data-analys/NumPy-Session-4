import numpy as np 

np.random.seed(42)

trip_id = np.arange(1,500)

distance_km = np.random.rand(500) * 24 + 1 

wait_min = np.random.randint(0,16,500)

hour = np.random.randint(6,24,500)

sugar_level = np.random.randint(0,4,500)


print(f"Trip Id:",trip_id.shape)
print(f"distance Km:",distance_km.shape)
print(f"wait min:",wait_min.shape)
print(f"hour:",hour.shape)
print(f"sugar level:",sugar_level.shape)
