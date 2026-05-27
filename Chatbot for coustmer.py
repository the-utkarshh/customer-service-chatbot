print("===================================")
print("   CUSTOMER SERVICE CHATBOT")
print("===================================")
print("Available Questions:")
print("- hello")
print("- products")
print("- price")
print("- refund")
print("- delivery")
print("- contact")
print("- exit")
print("===================================")

while True:

    user = input("\nYou: ").lower()

    if user == "hello":
        print("Bot: Hello! Welcome to our customer service.")

    elif user == "products":
        print("Bot: We sell laptops, smartphones, and headphones.")

    elif user == "price":
        print("Bot: Our products start from 499 rupees.")

    elif user == "refund":
        print("Bot: Refund is available within 7 days of purchase.")

    elif user == "delivery":
        print("Bot: Delivery usually takes 3 to 5 working days.")

    elif user == "contact":
        print("Bot: Contact us at support@gmail.com")

    elif user == "exit":
        print("Bot: Thank you for visiting. Have a nice day!")
        break

    else:
        print("Bot: Sorry, I did not understand your question.")