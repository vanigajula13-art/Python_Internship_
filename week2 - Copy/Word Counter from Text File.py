try:
    with open("sample.txt", "r") as file:
        content = file.read()

    words = content.split()
    lines = content.splitlines()
    characters = len(content)

    print("Word Counter")
    print("------------")
    print("Number of words:", len(words))
    print("Number of lines:", len(lines))
    print("Number of characters:", characters)

except FileNotFoundError:
    print("sample.txt not found.")