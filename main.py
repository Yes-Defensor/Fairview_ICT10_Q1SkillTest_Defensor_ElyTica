from pyscript import document, display


def spaghetti_carbonara_price(documentgetElementById("Spaghetti_Carbonara").checked):
    return 120 if document.getElementById("Spaghetti_Carbonara").checked else 0


def calculate_total_bill(
    spaghetti_carbonara_price=120,
    garlic_bread_price=50,
    caesar_salad_price=110
):
    # Return the sum of all item prices
    return spaghetti_carbonara_price + garlic_bread_price + caesar_salad_price


def generate_message(event=None):
    # Retrieve values from input fields
    name = document.getElementById("name").value
    Location = document.getElementById("Location").value
    Phone_number = document.getElementById("Phone-number").value


    # Calculate the total bill
    total_bill = calculate_total_bill()


    # Create the formatted message
    message = f"Student Profile\n" \
              f"👤 Name: {name}\n" \
              f"Location: {Location}\n" \
              f"Phone number: {Phone_number}\n\n" \
              f"📝 Notes:\n" \
              f"{name} lives in {Location}.\n" \
              f"\t Your bill comes to a total of ₱{total_bill}.\n"


    # Display the message
    output = document.getElementById("output")
    output.innerText += message + "\n\n"




