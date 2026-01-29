from pyscript import document

def classify_age(event):
    age = int(document.getElementById("age").value)

    if age < 13:
        result = "Child"
    elif age < 20:
        result = "Teenager"
    elif age < 60:
        result = "Adult"
    else:
        result = "Senior"

    document.getElementById("result").innerText = result

