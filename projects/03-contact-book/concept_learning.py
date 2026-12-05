contact = {
    "name": "Karan Khokhar",
    "phone": "99119xxxxx",
    "email": "example@email.com",
    "address": "Bajra, Jalandhar, Punjab, India, Earth, Solar System, Milky Way, Universe"
}


print(contact,"\nthis is the entire contact dictionary")

print(contact.get("name", "Unknown"))
print(contact.get("age", "Not provided"))
print(contact.get("address", "Not provided"))

contact["age"] = input("please enter your age:")

print(contact)
print("\nDictrionary after adding age")