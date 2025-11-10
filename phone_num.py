import phonenumbers
from phonenumbers import geocoder

while True:
    print('HEY WELCOME')
    number = input("Enter phone number (or type 'exit' to quit): ")

    if number.lower() == 'exit':
        print("Goodbye!")
        break

    try:
        # Parse the number
        user_phone = phonenumbers.parse(number)

        # Display location info
        location = geocoder.description_for_number(user_phone, 'en')
        if location:
            print(f"\n📍 Phone number location: {location}\n")
        else:
            print("\n❌ Could not determine location for this number.\n")
    except phonenumbers.NumberParseException:
        print("\n⚠️ Invalid phone number format. Please include country code (e.g., +1, +44, +91).\n")
