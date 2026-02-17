import json # for producing payloads
import os   

'''
collect_questionnaire

Used to collect data on the users writing tendencies
(how much they use acronyms, capitalization tendencies)
'''
def collect_questionnaire():
    questions = [
        "Do you prefer short, punchy sentences or long, complex ones?",
        "Do you strictly follow capitalization rules, or do you type in mostly lowercase?",
        "What is your favorite punctuation mark to use (e.g., em-dash, semicolon, ellipsis)?",
        "How do you typically sign off emails or messages?",
        "Do you use acronyms frequently (e.g., idk, tbh)? If yes, list a few.",
        "How do you naturally emphasize a point? (e.g., ALL CAPS, asterisks, repeated punctuation!!!)",
        "What is your default text-based laugh or reaction? (e.g., \"lol\", \"lmao\", \"haha\", \"heh\", an emoji)",
        "What is your typical message/paragraph length? (e.g., Rapid-fire single sentences, or large block-text paragraphs)",
        "Do you use formal transitional words (e.g., \"However\", \"Therefore\") or casual ones (e.g., \"But\", \"So anyway\")?",
        "How do you handle typos in live messages? (e.g., ignore them, send a follow-up message with an asterisk, edit the message)",
        "Do you use common internet abbreviations (e.g., \"rn\", \"tbh\", \"imo\") or type them out fully?",
        "When listing things, what is your preferred format? (e.g., dashes, numbered lists, or just inline separated by commas)",
        "Do you frequently ask rhetorical questions to make a point?",
        "How drastically does your tone change between an email and a Discord message? (e.g., Completely different persona vs. exactly the same)",
        "What are 2-3 slang terms or specific phrases you use almost daily?"
    ]

    answers = {}
    print("\nSTYLE QUESTIONNAIRE")
    for q in questions:
        print(f"\n{q}")
        ans = input("> ")
        answers[q] = ans.strip()

    return answers

'''
collect_data

Used to collect documents, emails and message strings
from the user, needed for fine-tuning to the user's
style.
'''
def collect_data():
    
    # collection of textual input
    data = {
        "documents": [],
        "emails": [],
        "messages": [],
        "questionnaire": {}
    }

    for category in ["documents", "emails", "messages"]:

        print(f"\nSAMPLING: {category.capitalize()}")
        print(f"PASTE A SINGLE {category[:-1]} AND PRESS ENTER. (Aim for at least 5)")
        print("Type NEXT to move onto the next category.\n")

        while True:

            user_input = input("> ")

            if user_input.strip().upper() == 'NEXT':
                break

            # non-empty string
            if user_input.strip():
                data[category].append(user_input.strip())
                print(f"{category[:-1]} added. Total {category}: {len(data[category])}")

    data["questionnaire"] = collect_questionnaire()

    output_path = "user_style_data.json"
    with open(output_path, "w", encoding="utf-8") as outfile:
        json.dump(data, outfile, indent=4)

    print(f"\nData successfully saved to {output_path}")
    return data

if __name__ == "__main__":
    collect_data()


