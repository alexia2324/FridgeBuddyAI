# Varianta mai robustă — categorii întregi, nu cuvinte izolate
FOOD_WORDS = [
    # proteine
    "egg", "chicken", "beef", "fish", "pork", "tofu", "lamb",
    # lactate
    "milk", "cheese", "butter", "cream", "yogurt",
    # legume/fructe
    "tomato", "potato", "onion", "garlic", "carrot", "pepper",
    # carbohidrați
    "rice", "pasta", "bread", "flour", "oat",
    # acțiuni culinare
    "cook", "bake", "fry", "boil", "recipe", "ingredient",
    "meal", "dish", "food", "eat", "dinner", "lunch", "breakfast"
]

def is_food_related(text):

    text = text.lower()

    for word in FOOD_WORDS:

        if word in text:
            return True

    return False