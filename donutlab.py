import tkinter as tk
from PIL import Image, ImageTk

# -----------------------------
# WINDOW
# -----------------------------

window = tk.Tk()
window.title("The Donut Lab")
window.state("zoomed")
window.configure(bg="white")

# -----------------------------
# DATA
# -----------------------------

sauces = [
    "Vanilla Icing",
    "Chocolate Icing",
    "Chocolate Syrup",
    "Caramel Syrup",
    "Lemon Icing",
    "Pineapple Sauce",
    "Strawberry Sauce",
    "Apple Sauce",
    "Pancake Syrup",
    "White Chocolate Sauce",
    "Dulce de Leche"
]

toppings = [
    "Chocolate Cookies",
    "Sprinkles",
    "Pecans",
    "Coconut",
    "Choco Fruit",
    "Maria Cookies",
    "Almonds",
    "Chocolate Sugar",
    "Glass Sugar",
    "Cinnamon Sugar",
    "Banana Slices"
]

preset_flavors = {
    "Churro": {
        "sauce": "Dulce de Leche",
        "topping": "Cinnamon Sugar"
    },

    "Cookies & Cream": {
        "sauce": "Vanilla Icing",
        "topping": "Chocolate Cookies"
    },

    "Pina Colada": {
        "sauce": "Pineapple Sauce",
        "topping": "Coconut"
    },

    "Sprinkles": {
        "sauce": "Vanilla Icing",
        "topping": "Sprinkles"
    },

    "French Toast": {
        "sauce": "Pancake Syrup",
        "topping": "Cinnamon Sugar"
    },

    "Turtle": {
        "sauce": "Chocolate Syrup + Caramel Syrup",
        "topping": "Pecans"
    },

    "Banana Foster": {
        "sauce": "Pancake Syrup",
        "topping": "Banana Slices"
    },

    "Coco Rayado": {
        "sauce": "Vanilla Icing",
        "topping": "Coconut"
    }
}


combination_limits = {
    6: 2,
    12: 3,
    24: 4,
    50: 4
}
#================================================
"""images =========== images """
#===================================================

milkshake_img = Image.open("images\milkshake.jpg")
milkshake_img = milkshake_img.resize((180, 180))
milkshake_photo = ImageTk.PhotoImage(milkshake_img)

coffee_img = Image.open("images\coffee.jpg")
coffee_img = coffee_img.resize((180, 180))
coffee_photo = ImageTk.PhotoImage(coffee_img)
 
sprinkles_img = Image.open("images\sprinkles.jpg")
sprinkles_img = sprinkles_img.resize((100, 100))

sprinkles_photo = ImageTk.PhotoImage(sprinkles_img)

cookies_img = Image.open("images\cookies.jpg")
cookies_img = cookies_img.resize((100, 100))

cookies_photo = ImageTk.PhotoImage(cookies_img)


pina_img = Image.open("images\pina_colada.jpg")
pina_img = pina_img.resize((100, 100))

pina_photo = ImageTk.PhotoImage(pina_img)

turtle_img = Image.open("images\turtle.jpg")
turtle_img = turtle_img.resize((100, 100))
turtle_photo = ImageTk.PhotoImage(turtle_img)

banana_img = Image.open("images\banana_foster.jpg")
banana_img = banana_img.resize((100, 100))
banana_photo = ImageTk.PhotoImage(banana_img)

coco_img = Image.open("images\coco_rayado.jpg")
coco_img = coco_img.resize((100, 100))
coco_photo = ImageTk.PhotoImage(coco_img)

french_img = Image.open("images\french_toast.jpg")
french_img = french_img.resize((100, 100))
french_photo = ImageTk.PhotoImage(french_img)

churro_img = Image.open("images\churro.jpg")
churro_img = churro_img.resize((100, 100))
churro_photo = ImageTk.PhotoImage(churro_img)


preset_images = {
    "Sprinkles": sprinkles_photo,
    "Pina Colada": pina_photo,
    "Cookies & Cream": cookies_photo,
    "Turtle": turtle_photo,
    "Banana Foster": banana_photo,
    "Coco Rayado": coco_photo,
    "French Toast": french_photo,
    "Churro": churro_photo
}

# -----------------------------
# STATE
# -----------------------------

selected_quantity = None
selected_sauce = None
selected_topping = None
milkshake_mode = False


current_combination = 1

final_orders = []
quantity_buttons = {}
sauce_buttons = {}
topping_buttons = {}
final_orders = []
drink_orders = []

# -----------------------------
# FUNCTIONS
# -----------------------------

def add_drink(drink_name):

    drink_orders.append(drink_name)

    update_order_summary()

def add_milkshake():

    global milkshake_mode

    milkshake_mode = True

    current_selection_label.config(
        text="🥤 MILKSHAKE MODE\n\nChoose a Sauce and a Topping"
    )

    sauce_title.config(fg="red")

def undo_last():

    global current_combination

    if len(drink_orders) > 0:

        drink_orders.pop()

    elif len(final_orders) > 0:

        final_orders.pop()

        if current_combination > 1:
            current_combination -= 1

    update_order_summary()


def clear_order():

    global selected_quantity
    global selected_sauce
    global selected_topping
    global current_combination

    selected_quantity = None
    selected_sauce = None
    selected_topping = None

    current_combination = 1

    final_orders.clear()
    drink_orders.clear()

    update_current_selection()
    update_order_summary()

def choose_quantity(quantity):

    global selected_quantity

    selected_quantity = quantity

    for button in quantity_buttons.values():
        button.config(bg="SystemButtonFace")

    quantity_buttons[quantity].config(bg="lightgreen")

    max_combos = combination_limits[selected_quantity]

    flavor_text = ""

    for combo in final_orders:
        flavor_text += f"✓ {combo['name']}\n"

    box_info_label.config(
        text=f"{selected_quantity} DONUT BOX\n\n"
             f"Combinations: {len(final_orders)}/{max_combos}\n\n"
             f"{flavor_text}"
    )

    update_current_selection()
    update_order_summary()

def on_mousewheel(event):
    canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )





def choose_sauce(sauce):

    global selected_sauce

    selected_sauce = sauce
    global milkshake_mode

    if milkshake_mode:

        sauce_title.config(
        fg="green"
        )

    current_selection_label.config(
        text=f"🥤 Milkshake\n\nSauce: {selected_sauce}\n\nChoose a topping or click Milkshake again"
    )

    for button in sauce_buttons.values():
        button.config(bg="SystemButtonFace")

    sauce_buttons[sauce].config(bg="lightgreen")

    update_current_selection()


def choose_topping(topping):

    global selected_topping
    global milkshake_mode

    selected_topping = topping

    for button in topping_buttons.values():
        button.config(bg="SystemButtonFace")

    topping_buttons[topping].config(bg="lightgreen")

    update_current_selection()

    if milkshake_mode and selected_sauce and selected_topping:

        drink_orders.append(
            f"Milkshake ({selected_sauce}, {selected_topping})"
    )

    milkshake_mode = False

    sauce_title.config(fg="black")

    current_selection_label.config(
        text="✓ Milkshake Added"
    )

    update_order_summary()
def update_current_selection():

    text = ""

    if not selected_quantity:

        text = "STEP 1\n\nChoose a donut box size"

    elif not selected_sauce:

        max_combos = combination_limits[selected_quantity]

        text = (
            f"STEP 2\n\n"
            f"Combination {current_combination} of {max_combos}\n\n"
            f"Choose a sauce"
        )

    else:

        max_combos = combination_limits[selected_quantity]

        topping_text = (
            selected_topping
            if selected_topping
            else "None (optional)"
        )

        text = (
            f"READY TO ADD\n\n"
            f"Combination {current_combination} of {max_combos}\n\n"
            f"Sauce: {selected_sauce}\n"
            f"Topping: {topping_text}\n\n"
            f"Click ADD DONUT TO BOX"
        )

    current_selection_label.config(text=text)


def add_combination():

    global selected_sauce
    global selected_topping
    global current_combination

    if not selected_quantity:
        return

    if not selected_sauce:
        return

    max_combos = combination_limits[selected_quantity]

    if len(final_orders) >= max_combos:
        return

    final_orders.append({
        "name": "Custom",
        "sauce": selected_sauce,
        "topping": selected_topping if selected_topping else "No Topping"
    })

    current_combination += 1

    selected_sauce = None
    selected_topping = None

    for button in sauce_buttons.values():
        button.config(bg="SystemButtonFace")

    for button in topping_buttons.values():
        button.config(bg="SystemButtonFace")

    update_current_selection()
    update_order_summary()

def add_preset(flavor_name):

    global current_combination

    if not selected_quantity:
        return

    max_combos = combination_limits[selected_quantity]

    if len(final_orders) >= max_combos:
        return

    sauce = preset_flavors[flavor_name]["sauce"]
    topping = preset_flavors[flavor_name]["topping"]

    final_orders.append({
        "name": flavor_name,
        "sauce": sauce,
        "topping": topping
})

    current_combination += 1

    max_combos = combination_limits[selected_quantity]

    box_info_label.config(
        text=f"{selected_quantity} DONUT BOX\n\nCombinations: {len(final_orders)}/{max_combos}"
    )

    update_order_summary()

def update_order_summary():

    text = "YOUR DONUT BOX\n\n"

    if selected_quantity:
        text += f"{selected_quantity} Mini Donuts\n\n"

    if len(final_orders) == 0:

        text += "No combinations yet"

    else:

        for i in range(len(final_orders)):

            combo = final_orders[i]

            text += f"Combination {i+1}\n"
            text += f"{combo['name']}\n"
            text += f"Sauce: {combo['sauce']}\n"
            text += f"Topping: {combo['topping']}\n\n"

    if len(drink_orders) > 0:

        text += "\nDRINKS\n\n"

        for drink in drink_orders:
            text += f"• {drink}\n"

    if selected_quantity:
        max_combos = combination_limits[selected_quantity]
        text += f"\n\n{len(final_orders)} / {max_combos} combinations used"

    order_summary_text.delete("1.0", tk.END)
    order_summary_text.insert(tk.END, text)

# -----------------------------
# TITLE
# -----------------------------

title = tk.Label(
    window,
    text="THE DONUT LAB",
    font=("Arial", 30, "bold"),
    bg="white"
)

title.pack(pady=15)

# -----------------------------
# MAIN AREA
# -----------------------------
main_frame = tk.Frame(window, bg="white")
main_frame.pack(fill="both", expand=True)

# -----------------------------
# LEFT PANEL (SCROLLABLE)
# -----------------------------

left_container = tk.Frame(main_frame, bg="white")
left_container.pack(
    side="left",
    fill="both",
    expand=True,
    padx=20
)

canvas = tk.Canvas(
    left_container,
    bg="white",
    highlightthickness=0
)

scrollbar = tk.Scrollbar(
    left_container,
    orient="vertical",
    command=canvas.yview
)

scrollable_frame = tk.Frame(
    canvas,
    bg="white"
)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

canvas.create_window(
    (0, 0),
    window=scrollable_frame,
    anchor="nw"
)

canvas.configure(
    yscrollcommand=scrollbar.set
)

canvas.pack(
    side="left",
    fill="both",
    expand=True
)

scrollbar.pack(
    side="right",
    fill="y"
)

left_frame = scrollable_frame
canvas.bind_all(
    "<MouseWheel>",
    on_mousewheel
)

# -----------------------------
# RIGHT PANEL
# -----------------------------

right_frame = tk.Frame(
    main_frame,
    bg="#f2f2f2",
    width=350
)

right_frame.pack(
    side="right",
    fill="y",
    padx=20,
    pady=20
)

right_frame.pack_propagate(False)

# -----------------------------
# 
# QUANTITY
# -----------------------------

quantity_title = tk.Label(
    left_frame,
    text="Choose Quantity",
    font=("Arial", 18, "bold"),
    bg="white"
)

quantity_title.pack()

quantity_frame = tk.Frame(left_frame, bg="white")
quantity_frame.pack(pady=10)

quantities = [6, 12, 24, 50]

for quantity in quantities:

    button = tk.Button(
        quantity_frame,
        text=str(quantity),
        width=10,
        height=3,
        font=("Arial", 14, "bold"),
        command=lambda q=quantity: choose_quantity(q)
    )
    quantity_buttons[quantity] = button

    button.pack(side="left", padx=10)


# -----------------------------
# PRESET FLAVORS
# -----------------------------

preset_title = tk.Label(
    left_frame,
    text="⭐ Signature Flavors",
    font=("Arial", 18, "bold"),
    bg="white"
)

preset_title.pack(pady=5)

preset_frame = tk.Frame(left_frame, bg="white")
preset_frame.pack()

preset_names = list(preset_flavors.keys())

for i in range(len(preset_names)):

    flavor = preset_names[i]

    if flavor in preset_images:
        button_image = preset_images[flavor]
    else:
        button_image = None

    button = tk.Button(
    preset_frame,
    text=flavor,
    image=button_image,
    compound="top",
    font=("Arial", 10, "bold"),
    bg="#ffe4b5",
    command=lambda f=flavor: add_preset(f)
)

    row = i // 4
    col = i % 4

    button.grid(
        row=row,
        column=col,
        padx=4,
        pady=4
    )



drinks_title = tk.Label(
    left_frame,
    text="🥤 Drinks & Add-ons",
    font=("Arial", 18, "bold"),
    bg="white"
)
drinks_title.pack(pady=10)

drinks_frame = tk.Frame(left_frame, bg="white")
drinks_frame.pack()

milkshake_button = tk.Button(
    drinks_frame,
    image=milkshake_photo,
    text="Milkshake",
    compound="top",
    font=("Arial", 12, "bold"),
    command=add_milkshake
)

milkshake_button.grid(row=0, column=0, padx=20)

milkshake_label = tk.Label(
    drinks_frame,
    text="10oz Milkshake\nIncludes Whipped Cream\nChoose 1 Sauce + 1 Topping",
    justify="center",
    bg="white",
    font=("Arial", 10)
)

milkshake_label.grid(row=1, column=0)
milkshake_status = tk.Label(
    drinks_frame,
    text="",
    fg="blue",
    bg="white",
    font=("Arial", 10, "bold")
)

milkshake_status.grid(row=2, column=0)


coffee_button = tk.Button(
    drinks_frame,
    image=coffee_photo,
    text="Coffee",
    compound="top",
    font=("Arial", 12, "bold"),
    command=lambda: add_drink("Coffee")
)

coffee_button.grid(row=0, column=1, padx=20)

coffee_label = tk.Label(
    drinks_frame,
    text="12oz Fresh Coffee\nServed Hot\nPerfect with Donuts",
    justify="center",
    bg="white",
    font=("Arial", 10)
)

coffee_label.grid(row=1, column=1)





# -----------------------------
# SAUCES
# -----------------------------

sauce_title = tk.Label(
    left_frame,
    text="Choose Sauce",
    font=("Arial", 18, "bold"),
    bg="white"
)

sauce_title.pack(pady=15)

sauce_frame = tk.Frame(left_frame, bg="white")
sauce_frame.pack()

for i in range(len(sauces)):

    button = tk.Button(
        sauce_frame,
        text=sauces[i],
        width=16,
        height=2,
        font=("Arial", 11),
        command=lambda s=sauces[i]: choose_sauce(s)
    )

    sauce_buttons[sauces[i]] = button

    row = i // 4
    col = i % 4

    button.grid(
        row=row,
        column=col,
        padx=4,
        pady=4
    )

# -----------------------------
# TOPPINGS
# -----------------------------

topping_title = tk.Label(
    left_frame,
    text="Choose Topping (Optional)",
    font=("Arial", 18, "bold"),
    bg="white"
)

topping_title.pack(pady=15)

topping_frame = tk.Frame(left_frame, bg="white")
topping_frame.pack()

for i in range(len(toppings)):

    button = tk.Button(
        topping_frame,
        text=toppings[i],
        width=16,
        height=2,
        font=("Arial", 11),
        command=lambda t=toppings[i]: choose_topping(t)
    )
    
    topping_buttons[toppings[i]] = button

    row = i // 4
    col = i % 4

    button.grid(
        row=row,
        column=col,
        padx=4,
        pady=4
    )

# -----------------------------
# CURRENT COMBINATION
# -----------------------------

current_selection_label = tk.Label(
    right_frame,
    text="Choose a quantity first",
    font=("Arial", 16),
    bg="white",
    justify="left"
)

current_selection_label.pack(pady=5)

button_frame = tk.Frame(right_frame, bg="#f2f2f2")
button_frame.pack(pady=15)

add_button = tk.Button(
    button_frame,
    text="ADD DONUT TO BOX",
    font=("Arial", 14, "bold"),
    bg="black",
    fg="white",
    width=18,
    command=add_combination
)

add_button.pack(pady=5)

undo_button = tk.Button(
    button_frame,
    text="UNDO",
    font=("Arial", 14, "bold"),
    bg="orange",
    width=18,
    command=undo_last
)

undo_button.pack(pady=5)

clear_button = tk.Button(
    button_frame,
    text="CLEAR ORDER",
    font=("Arial", 14, "bold"),
    bg="red",
    fg="white",
    width=18,
    command=clear_order
)

clear_button.pack(pady=5)



# -----------------------------
# ORDER BOX
# -----------------------------

order_title = tk.Label(
    right_frame,
    text="YOUR DONUT BOX",
    font=("Arial", 20, "bold"),
    bg="#f2f2f2"
)

order_title.pack(pady=15)

box_info_label = tk.Label(
    right_frame,
    text="Choose a quantity first",
    font=("Arial", 12, "bold"),
    bg="white",
    justify="left"
)

box_info_label.pack(pady=5)

order_summary_text = tk.Text(
    right_frame,
    font=("Arial", 14),
    wrap="word",
    height=20
)

order_summary_text.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=15
)

# -----------------------------
# START
# -----------------------------

window.mainloop()