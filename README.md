# 🌤️ Real-Time Data Fetcher

A Python-based application that fetches real-time **weather information** and **currency exchange rates** from public APIs.

The project demonstrates the use of Python modules, HTTP requests, JSON data handling, date and time, functions, error handling, and file operations.

## 📌 Features

* 🌦️ Fetch current weather information
* 💱 Fetch real-time currency exchange rates
* 💾 Save the latest result to a JSON file
* 📂 View previously saved data
* 🛡️ Handle API and file-related errors
* 🕒 Display fetched date and time
* 📋 Simple command-line menu

## 🛠️ Technologies Used

* Python
* Requests
* JSON
* DateTime
* Public REST APIs

## 🌐 APIs Used

### Weather API

The project uses the `wttr.in` public weather API.

```text
https://wttr.in/
```

No API key is required.

### Currency API

The project uses the ExchangeRate API.

```text
https://open.er-api.com/
```

No API key is required.

## 📁 Project Structure

```text
Real-Time-Data-Fetcher/
│
├── data_fetcher.py
├── data.json
└── README.md
```

### File Description

| File              | Description                    |
| ----------------- | ------------------------------ |
| `data_fetcher.py` | Main Python program            |
| `data.json`       | Stores the latest fetched data |
| `README.md`       | Project documentation          |

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/akibhasan24/real-time-data-fetcher.git
```

### 2. Open the project folder

```bash
cd real-time-data-fetcher
```

### 3. Install the required package

```bash
pip install requests
```

## ▶️ Run the Program

Run the following command:

```bash
python data_fetcher.py
```

## 📋 Main Menu

```text
========== Data Fetcher ==========
1. Current Weather
2. Currency Exchange Rate
3. Save Result to JSON File
4. View Previous Saved Data
5. Exit
==================================
```

## 🌦️ Weather Example

```text
Enter your choice: 1
Enter city name: Dhaka

------ Weather Report ------
City: Dhaka
Temperature: 30°C
Humidity: 70%
Wind Speed: 10 km/h
Condition: Partly cloudy
Fetched At: 17-08-2026 05:10 AM
----------------------------
```

> Weather information is fetched in real time, so temperature, humidity, wind speed, and conditions may vary.

## 💱 Currency Example

```text
Enter your choice: 2
Base Currency: USD
Target Currency: BDT

------ Currency Exchange Rate ------
1 USD = 122.45 BDT
Fetched At: 17-08-2026 05:12 AM
------------------------------------
```

> Exchange rates are fetched from the public API and may change over time.

## 💾 Save Data

After fetching weather or currency data, select:

```text
3. Save Result to JSON File
```

The latest result will be saved in:

```text
data.json
```

Example:

```json
{
    "type": "weather",
    "city": "Dhaka",
    "temperature": 30,
    "humidity": 70,
    "wind_speed": 10,
    "condition": "Partly cloudy",
    "time": "2026-08-17 05:10:20"
}
```

## 📂 View Previous Data

Select:

```text
4. View Previous Saved Data
```

The program reads the saved information from `data.json` and displays it in a user-friendly format.

If the file does not exist, the program informs the user instead of crashing.

## 🧠 Python Concepts Demonstrated

This project demonstrates:

* Importing Python modules
* Functions
* Variables
* User input
* Conditional statements
* Loops
* Exception handling
* HTTP requests
* JSON parsing
* JSON file writing
* JSON file reading
* Date and time formatting
* Global variables
* API integration

## 🎯 Assignment Objectives Covered

| Requirement        | Status |
| ------------------ | ------ |
| Weather API        | ✅      |
| Currency API       | ✅      |
| HTTP Requests      | ✅      |
| JSON Handling      | ✅      |
| Date & Time        | ✅      |
| Save Data          | ✅      |
| Read Previous Data | ✅      |
| Error Handling     | ✅      |
| Menu System        | ✅      |
| Single Python File | ✅      |

## 👨‍💻 Author

**Akib Hasan**

Software Engineering Student


## 📄 License

This project was created for educational and academic purposes.
