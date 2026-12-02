from chat import chat

PROMPT = "who are you"


def show_responses(temperature):
    print("### Temperature " + str(temperature))
    print()
    for number in range(1, 6):
        response = chat(PROMPT, temperature)
        print("Response " + str(number) + ": " + response)
        print()


for temp in [1.0, 2.0, 3.0, 4.0, 5.0]:
    show_responses(temp)
