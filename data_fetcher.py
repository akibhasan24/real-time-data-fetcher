import requests
import json
from datetime import datetime


# Store the latest fetched data
latest_data = None


# -------------------- Weather Function --------------------
def weather():
    global latest_data

    city = input("Enter city name: ").strip()

    if not city:
        print("City name cannot be empty.")
        return

    url = f"https://wttr.in/{city}?format=j1"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        current = data["current_condition"][0]

        # Use the city entered by the user
        city_name = city

        temperature = int(current["temp_C"])
        humidity = int(current["humidity"])
        wind_speed = int(current["windspeedKmph"])
        condition = current["weatherDesc"][0]["value"]

        fetched_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        latest_data = {
            "type": "weather",
            "city": city_name,
            "temperature": temperature,
            "humidity": humidity,
            "wind_speed": wind_speed,
            "condition": condition,
            "time": fetched_time
        }

        print("\n------ Weather Report ------")
        print(f"City: {city_name}")
        print(f"Temperature: {temperature}°C")
        print(f"Humidity: {humidity}%")
        print(f"Wind Speed: {wind_speed} km/h")
        print(f"Condition: {condition}")

        display_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")
        print(f"Fetched At: {display_time}")
        print("----------------------------")

    except requests.exceptions.RequestException:
        print("Error: Could not connect to the weather API.")

    except (KeyError, IndexError, ValueError):
        print("Error: Invalid data received from the weather API.")


# -------------------- Currency Function --------------------
def currency():
    global latest_data

    base = input("Base Currency: ").strip().upper()
    target = input("Target Currency: ").strip().upper()

    if not base or not target:
        print("Currency codes cannot be empty.")
        return

    url = f"https://open.er-api.com/v6/latest/{base}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data.get("result") != "success":
            print("Error: Invalid base currency.")
            return

        rates = data["rates"]

        if target not in rates:
            print("Error: Target currency not found.")
            return

        rate = rates[target]

        fetched_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        latest_data = {
            "type": "currency",
            "base": base,
            "target": target,
            "rate": rate,
            "time": fetched_time
        }

        print("\n------ Currency Exchange Rate ------")
        print(f"1 {base} = {rate:.2f} {target}")
        print(f"Fetched At: {datetime.now().strftime('%d-%m-%Y %I:%M %p')}")
        print("------------------------------------")

    except requests.exceptions.RequestException:
        print("Error: Could not connect to the currency API.")

    except (KeyError, ValueError):
        print("Error: Invalid data received from the currency API.")


# -------------------- Save JSON Function --------------------
def save_json():
    global latest_data

    if latest_data is None:
        print("No data available to save.")
        print("Please fetch weather or currency data first.")
        return

    try:
        with open("data.json", "w") as file:
            json.dump(latest_data, file, indent=4)

        print("\nLatest result saved successfully to data.json")

    except IOError:
        print("Error: Could not save data.")


# -------------------- View JSON Function --------------------
def view_json():
    try:
        with open("data.json", "r") as file:
            data = json.load(file)

        print("\n------ Last Saved Data ------")

        if data["type"] == "weather":

            print("Type: Weather")
            print(f"City: {data['city']}")
            print(f"Temperature: {data['temperature']}°C")
            print(f"Humidity: {data['humidity']}%")
            print(f"Wind Speed: {data['wind_speed']} km/h")
            print(f"Condition: {data['condition']}")
            print(f"Saved Time: {data['time']}")

        elif data["type"] == "currency":

            print("Type: Currency")
            print(f"Base Currency: {data['base']}")
            print(f"Target Currency: {data['target']}")
            print(
                f"Exchange Rate: 1 {data['base']} = "
                f"{data['rate']:.2f} {data['target']}"
            )
            print(f"Saved Time: {data['time']}")

        print("-----------------------------")

    except FileNotFoundError:
        print("\nNo saved data found.")
        print("Please fetch and save some data first.")

    except json.JSONDecodeError:
        print("Error: data.json contains invalid JSON data.")

    except KeyError:
        print("Error: Invalid data format in data.json.")


# -------------------- Main Menu --------------------
def main_menu():

    while True:

        print("\n========== Data Fetcher ==========")
        print("1. Current Weather")
        print("2. Currency Exchange Rate")
        print("3. Save Result to JSON File")
        print("4. View Previous Saved Data")
        print("5. Exit")
        print("==================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            weather()

        elif choice == "2":
            currency()

        elif choice == "3":
            save_json()

        elif choice == "4":
            view_json()

        elif choice == "5":
            print("\nThank you for using Data Fetcher!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice. Please enter a number from 1 to 5.")


# -------------------- Program Starts Here --------------------
if __name__ == "__main__":
    main_menu()