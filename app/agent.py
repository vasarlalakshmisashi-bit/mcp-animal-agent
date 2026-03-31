from app.mcp_server import get_animal_info

def animal_agent(user_query: str):
    query = user_query.lower()

    animals = ["tiger", "elephant", "lion", "giraffe", "zebra"]
    selected_animal = None

    for animal in animals:
        if animal in query:
            selected_animal = animal
            break

    if not selected_animal:
        return "Please ask about one of these animals: Tiger, Elephant, Lion, Giraffe, or Zebra."

    data = get_animal_info(selected_animal)

    if "error" in data:
        return "Sorry, I couldn't find information for that animal."

    response = f"""
Animal Name: {data['name']}
Habitat: {data['habitat']}
Diet: {data['diet']}
Lifespan: {data['lifespan']}
Conservation Status: {data['status']}
"""
    return response.strip()