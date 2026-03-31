from app.animal_data import animal_db

def get_animal_info(animal_name: str):
    animal_name = animal_name.lower().strip()
    return animal_db.get(animal_name, {"error": "Animal not found"})