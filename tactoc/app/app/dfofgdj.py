import tkinter as tk

recipes = {
    "Ti'hilo": {
        "ingredients": ["barley flour", "water", "spicy sauce"],
        "category": "Ethiopian",
        "serving": "Served with extra sauce in a clay bowl."
    },
    "Fuul": {
        "ingredients": ["fava beans", "tomato", "onion", "bread"],
        "category": "Ethiopian",
        "serving": "Served with bread or injera for breakfast."
    },
    "Asa Tibs": {
        "ingredients": ["fish", "lemon", "garlic", "onion", "oil"],
        "category": "Ethiopian",
        "serving": "Best served hot with injera or bread."
    },
    "Falafel Wrap": {
        "ingredients": ["chickpeas", "garlic", "onion", "parsley", "bread"],
        "category": "Middle Eastern",
        "serving": "Wrap in pita bread with tahini sauce."
    },
    "Korean Bibimbap": {
        "ingredients": ["rice", "egg", "soy sauce", "spinach", "carrot"],
        "category": "Korean",
        "serving": "Serve in a hot bowl with chili paste and sesame oil."
    },
    "Thai Mango Sticky Rice": {
        "ingredients": ["mango", "sticky rice", "coconut milk", "sugar"],
        "category": "Thai",
        "serving": "Serve warm rice with cold sliced mango."
    },
    "Greek Salad": {
        "ingredients": ["tomato", "cucumber", "feta", "olive oil"],
        "category": "Greek",
        "serving": "Serve chilled with fresh oregano or basil."
    },
    "Stuffed Bell Peppers": {
        "ingredients": ["bell pepper", "rice", "onion", "cheese"],
        "category": "Mediterranean",
        "serving": "Bake and top with melted cheese or herbs."
    },
    "Vegetarian Quesadilla": {
        "ingredients": ["tortilla", "cheese", "beans", "tomato"],
        "category": "Mexican",
        "serving": "Grill and slice into wedges. Serve with salsa."
    },
    "Japanese Onigiri": {
        "ingredients": ["rice", "seaweed", "salt", "tuna", "mayonnaise"],
        "category": "Japanese",
        "serving": "Shape into triangles and wrap with seaweed."
    },
    "Italian Bruschetta": {
        "ingredients": ["bread", "tomato", "garlic", "basil", "olive oil"],
        "category": "Italian",
        "serving": "Serve toasted with tomato topping."
    }
}

tips = {
    "Ti'hilo": "Use fermented barley for better taste.",
    "Fuul": "Mash the beans while hot and add a drizzle of olive oil.",
    "Asa Tibs": "Marinate the fish with lemon juice before frying.",
    "Falafel Wrap": "Use soaked dry chickpeas for better texture.",
    "Korean Bibimbap": "Mix everything with chili paste just before eating.",
    "Thai Mango Sticky Rice": "Use coconut cream for extra richness.",
    "Greek Salad": "Use ripe tomatoes and real feta cheese.",
    "Stuffed Bell Peppers": "Blanch peppers first for softer texture.",
    "Vegetarian Quesadilla": "Use two tortillas for better flipping.",
    "Japanese Onigiri": "Wet hands with salted water to shape easily.",
    "Italian Bruschetta": "Toast bread before adding toppings to avoid sogginess."
}

def find_recipe():
    user_input = entry.get().lower().split(", ")
    best_match = ""
    best_score = 0
    missing_items = []

    for recipe, data in recipes.items():
        ingredients = data["ingredients"]
        matches = sum(1 for item in ingredients if item in user_input)
        if matches > best_score:
            best_score = matches
            best_match = recipe
            missing_items = [item for item in ingredients if item not in user_input]

    if best_score > 0:
        tip = tips.get(best_match, "No tip available.")
        category = recipes[best_match]["category"]
        serving = recipes[best_match]["serving"]
        result = f"🍽️ Recipe: {best_match}\n"
        result += f"🌍 Category: {category}\n"
        result += f"✅ Tip: {tip}\n"
        result += f"🍴 Serving: {serving}\n"
        if missing_items:
            result += f"🛒 Missing: {', '.join(missing_items)}"
        else:
            result += "🎉 You have all the ingredients!"
        result_label.config(text=result, fg="green")
    else:
        result_label.config(text="❌ No close recipe found. Try adding more ingredients.", fg="red")


def clear_fields():
    entry.delete(0, tk.END)
    result_label.config(text="")

window = tk.Tk()
window.title("Smart Recipe Helper")
window.geometry("500x470")
window.configure(bg="#f9f9f9")

tk.Label(window, text="Smart Recipe Helper", font=("Arial", 18, "bold"), bg="#f9f9f9").pack(pady=10)
tk.Label(window, text="Enter ingredients (comma-separated):", bg="#f9f9f9", font=("Arial", 12)).pack()
entry = tk.Entry(window, width=50, font=("Arial", 12))
entry.pack(pady=8)

btn_frame = tk.Frame(window, bg="#f9f9f9")
btn_frame.pack()
tk.Button(btn_frame, text="🔍 Find Recipe", command=find_recipe, bg="#4CAF50", fg="white", width=15).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="❌ Clear", command=clear_fields, bg="#f44336", fg="white", width=10).grid(row=0, column=1)

result_label = tk.Label(window, text="", wraplength=460, font=("Arial", 12), bg="#f9f9f9", justify="left")
result_label.pack(pady=20)

window.mainloop()


