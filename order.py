from pyscript import display, document

restaurant_name = "Pastee Co."
owner_name = "Shia Cruz"
year_established = 2024
product_names = ["Pasteeccino","Shiloh Coffee","Pasteemisu","Pastee Cookies n' Cream Frappe","Skibs Croissant"]
menu_prices = [115.00, 95.00, 60.00, 160.00, 75.00]

display(restaurant_name, target="restaurantName")
display(f"Owner: {owner_name}", target="ownerName")
display(f"Since {year_established}", target="yearEstablished")

for i in range(5):
    document.getElementById(f"product{i+1}").innerHTML = product_names[i]
    document.getElementById(f"check{i+1}").value = menu_prices[i]

def place_order(event=None):
    name = document.getElementById("input1").value
    address = document.getElementById("input2").value
    phone = document.getElementById("input3").value

    total_price = 0.0

    for i in range(5):
        check = document.getElementById(f"check{i+1}")
        if check.checked:
            total_price += float(check.value)

    document.getElementById("summaryName").innerHTML = f"Order For: <u>{name}</u>"
    document.getElementById("summaryAddress").innerHTML = f"Address: <u>{address}</u>"
    document.getElementById("summaryPhone").innerHTML = f"Contact Number: <u>{phone}</u>"
    document.getElementById("summaryTotal").innerHTML = f"Total: <u>₱{total_price:.2f}</u>"
    document.getElementById("ordercard").style.display = "block"