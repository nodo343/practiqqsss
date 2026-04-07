people = []
stop_words = {"stop", "exit"}

while True:
    name = input("input name: ").strip()
    if name.lower() in stop_words:
        break

    age_input = input("input age: ").strip()
    if age_input.lower() in stop_words:
        break

    while not age_input.isdigit():
        age_input = input("Please enter a valid age: ").strip()
        if age_input.lower() in stop_words:
            break

    if age_input.lower() in stop_words:
        break

    profession = input("input profession: ").strip()
    if profession.lower() in stop_words:
        break

    person = {
        "name": name,
        "age": int(age_input),
        "profession": profession,
    }
    people.append(person)

print(people)
