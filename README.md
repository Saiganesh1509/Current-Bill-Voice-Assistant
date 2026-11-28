# CurrentSaathi – Voice-Based Electricity Bill Assistant

CurrentSaathi is a multilingual, voice-enabled electricity bill assistant designed to make electricity bill enquiries easier for people in rural and semi-urban India.

Users can use Telugu, Hindi, or English to check sample electricity bills using their consumer number.

## Problem

Many people, especially elderly citizens and people with limited digital literacy, find it difficult to navigate online electricity services to check their bills and due dates.

## Solution

CurrentSaathi provides a simple interface with voice and text-based bill enquiries.

## Features

- Multilingual interface: Telugu, Hindi, and English.
- Voice input using browser speech recognition.
- Text-based consumer number entry.
- Electricity bill amount and due-date lookup.
- Payment status display.
- Simulated payment with user confirmation.
- SQLite database for sample bill records.
- Docker support for easy setup.

## Technology Stack

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Web Speech API
- Docker and Docker Compose

## Run with Docker

Requirements: Docker Desktop and Docker Compose.

Clone the repository and open its folder in a terminal.

Run:

```bash
docker compose up --build
```

Open:

http://localhost:5000

To stop the application:

```bash
docker compose down
```

## Run Without Docker

Requirements: Python 3.12 or later.

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python app.py
```

Open:

http://localhost:5000

## Demo Consumer Numbers

| Consumer Number | Customer | Amount | Status |
|---|---|---:|---|
| 1234567890 | Ravi Kumar | ₹850 | Unpaid |
| 9876543210 | Lakshmi Devi | ₹1,250 | Paid |
| 4567891230 | Sai Ganesh | ₹640 | Unpaid |

## Important Demo Disclaimer

This is a prototype using fictional sample electricity bill data.

It is not connected to any electricity distribution company, official consumer database, or real payment gateway.

Payments are simulated only. No real money is transferred.

## Voice Requirements

Voice recognition and speech output depend on browser and operating-system support. Microphone permission and an internet connection may be required for browser speech services.

Text entry is available as an alternative.

## Future Improvements

- Integration with official electricity board APIs, subject to authorization.
- Secure user authentication.
- Real bill notifications and reminders.
- Additional Indian languages.
- Accessible support for elderly and low-literacy users.

## Project Goal

To make essential electricity bill information easier to access through simple, inclusive, multilingual voice interaction.