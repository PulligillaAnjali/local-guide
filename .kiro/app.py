def local_guide(area, time):
    return f"""
If you are in {area} around {time}, 
locals usually prefer street food.

Try something spicy and authentic.
Bhai, Hyderabad food scene is mast!
"""

area = input("Enter area: ")
time = input("Enter time (morning/evening/night): ")

print(local_guide(area, time))