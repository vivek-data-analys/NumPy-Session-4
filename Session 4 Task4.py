import numpy as np 

hour = np.random.randint(6,24,500)
distance_km = np.random.rand(500) * 24 + 1 
wait_min = np.random.randint(0,16,500)
sugar_level = np.random.randint(0,4,500)

distance_col = distance_km.reshape(500,1)

rate_per_km = np.array([10,12,14]).reshape(1,3)

base_fare = np.array([[30,20,10]])

plan_fares = base_fare + (distance_col * rate_per_km)

print("plan fares shape:",plan_fares.shape)

total_revenue = plan_fares.sum(axis=0)

print("Total Revenue of Each Plan:",total_revenue)

assert plan_fares.shape == (500,3)

print("All assertion passed!")