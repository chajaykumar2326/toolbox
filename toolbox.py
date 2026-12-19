import ollama

TOOLS = {
    "1": ("Summarize", "Summarize this in 3 short bullet points:"),
    "2": ("Translate to Hindi", "Translate this text to Hindi:"),
    "3": ("Make quiz questions", "Write 3 quiz questions with answers based on this text:"),
    "4": ("Fix grammar", "Fix the grammar and spelling of this text:"),
}

def ask_ai(instruction, text):
    response = ollama.chat(
        model="llama3.2",
        messages=[{"role": "user", "content": instruction + "\n\n" + text}],
    )
    return response["message"]["content"]

def read_text():
    print("Paste your text. When finished, type END on a new line and press Enter.")
    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)
    return "\n".join(lines)

while True:
    print("\nAI Toolbox")
    for key, (name, _) in TOOLS.items():
        print(key + ". " + name)
    print("q. Quit")
    choice = input("Choose: ").strip().lower()

    if choice == "q":
        break
    if choice not in TOOLS:
        print("Please choose 1, 2, 3, 4 or q.")
        continue

    text = read_text()
    name, instruction = TOOLS[choice]
    print("\n" + name + " result:")
    print(ask_ai(instruction, text))
