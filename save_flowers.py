data=[
    "Andromeda - Shrub",
    "Bellflower - Flower",
    "China Pink - Flower",
    "Daffodil - Flower",
    "Evening Primrose - Flower",
    "French Marigold - Flower",
    "Hydrangea - Shrub",
    "Iris - Flower",
    "Japanese Camellia - Shrub",
    "Lavender - Shrub",
    "Lilac- Shrub",
    "Magnolia - Shrub",
    "Peony - Shrub",
    "Queen Anne's Lace - Flower",
    "Red Hot Poker - Flower",
    "Snapdragon - Flower",
    "Sunflower - Flower",
    "Tiger Lily - Flower",
    "Witch Hazel - Shrub",
]

#1st method to write the file
plants_filename="New_file_Plants.txt"

with open(plants_filename,"w") as plants:
    for plant in data:
        print(plant,file=plants)

lists=[]
#extracting data back into console 
with open (plants_filename) as plants:
    for plant in plants:
        lists.append(plant.rstrip())
print(lists)  


#2nd method to write the file
plants_filename="Plants_flowers_write.txt"
with open(plants_filename,"w") as plants:
    for plant in data:
        print(plants.write(plant))


""" Why the difference in both output is because the print functions calls a special method 
__str__ before printing the object.The methods called __str__.It returns the string representation 
of the object.Thats what allows print to print the object to the screen.
"""        


