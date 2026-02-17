RENOVATION_QUESTIONS = [
    "Do you own your home?",
    "Is your budget over ten thousand dollars?",
    "Are you planning to start within three months?"
]

LOAN_QUESTIONS = [
    "Are you a salaried employee?",
    "Is your monthly salary above twenty five thousand rupees?",
    "Do you live in a metro city?"
]


def get_questions(bot_type):
    return RENOVATION_QUESTIONS if bot_type == "renovation" else LOAN_QUESTIONS


def evaluate(bot_type, answers):

    questions = get_questions(bot_type)

    # ✅ Ensure full conversation completed
    if len(answers) != len(questions):
        return "Error", "Conversation incomplete."

    # ✅ All answers YES
    if all(answers):
        if bot_type == "renovation":
            return "Hot Lead", "You qualify as a priority customer."
        else:
            return "Eligible", "You are eligible. Our agent will call you soon."

    # ❌ Any answer NO
    else:
        if bot_type == "renovation":
            return "Not Qualified", "Thank you for calling."
        else:
            return "Not Eligible", "You do not meet eligibility criteria."














# RENOVATION_QUESTIONS = [
#     "Do you own your home?",
#     "Is your budget over ten thousand dollars?",
#     "Are you planning to start within three months?"
# ]

# LOAN_QUESTIONS = [
#     "Are you a salaried employee?",
#     "Is your monthly salary above twenty five thousand rupees?",
#     "Do you live in a metro city?"
# ]


# def evaluate(bot_type, answers):

#     if len(answers) != 3:
#         return "Error", "Conversation incomplete."

#     if all(answers):
#         if bot_type == "renovation":
#             return "Hot Lead", "You qualify as a priority customer."
#         else:
#             return "Eligible", "You are eligible. Our agent will call you soon."

#     else:
#         if bot_type == "renovation":
#             return "Not Qualified", "Thank you for calling."
#         else:
#             return "Not Eligible", "You do not meet eligibility criteria."



# def get_questions(bot_type):
#     return RENOVATION_QUESTIONS if bot_type == "renovation" else LOAN_QUESTIONS
