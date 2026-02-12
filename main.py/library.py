
import re

def get_response(user_input):
    text = user_input.lower().strip()

    # Exit
    if text in ["bye", "exit", "quit"]:
        return "Thank you for using the Library Chatbot. Goodbye!"

    # Greetings
    if re.search(r"\b(hi|hello|hey)\b", text):
        return "Hello! Welcome to the Library. How can I help you?"

    # Library timings
    if re.search(r"\b(timing|hours|open|close)\b", text):
        return "The library is open from 9:00 AM to 6:00 PM, Monday to Saturday."

    # Book availability
    if re.search(r"\b(book|available|availability)\b", text):
        return "You can check book availability at the library counter or through the online catalog."

    # Issue books
    if re.search(r"\b(issue|borrow)\b", text):
        return "You can issue up to 3 books for a period of 14 days."

    # Return books
    if re.search(r"\b(return)\b", text):
        return "Books must be returned on or before the due date to avoid fines."

    # Fine details
    if re.search(r"\b(fine|penalty)\b", text):
        return "The fine is ₹2 per day for each overdue book."

    # Membership
    if re.search(r"\b(membership|member|register)\b", text):
        return "Library membership is available for students and staff with a valid ID."

    # Default response
    return "Sorry, I didn't understand that. You can ask about timings, books, fines, or membership."

def library_chatbot():
    print("LibraryBot: Welcome to the Rule-Based Library Chatbot!")
    print("LibraryBot: Type 'bye' to exit.\n")

    while True:
        user = input("You: ")
        response = get_response(user)
        print("LibraryBot:", response)

        if user.lower().strip() in ["bye", "exit", "quit"]:
            break

# Run chatbot
library_chatbot()
