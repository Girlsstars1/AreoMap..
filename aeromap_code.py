import json
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

# ==========================================
# كود التطبيق الأساسي (منطق المشروع بلغة Python)
# ==========================================

# Flight Database
flights = {
    "SV123": {
        "airline": "Saudia",
        "from": "Al-Qassim",
        "to": "Shanghai",
        "from_code": "ELQ",
        "to_code": "PVG",
        "terminal": "5",
        "gate": "26",
        "boarding": "7:30 PM",
        "departure": "8:05 PM",
        "seat": "14A",
        "status": "On Time",
        "duration": "8h 30m",
        "countdown_sec": 1899  # 31:39 دقيقة للعرض التجريبي
    }
}


# Search Flight
def search_flight(number):
    number = number.strip().upper()
    if number in flights:
        return flights[number]
    else:
        return "Flight not found"


# Crowd Indicator
def check_crowd(percentage):
    if percentage < 40:
        return "Green - Low"
    elif percentage < 70:
        return "Yellow - Medium"
    else:
        return "Red - High"


# Alternative Route
def alternative_route(percentage):
    if percentage >= 70:
        return "Alternative route available"
    else:
        return "Keep current route"


# Checklist
checklist = {
    "Passport": False,
    "Boarding Pass": False,
    "ID": False,
    "Luggage": False
}


def update_checklist(item, state=True):
    if item in checklist:
        checklist[item] = state
    return checklist


# ==========================================
# تشغيل تجريبي من الطرفية (للتدريب على input و print)
# لا يعمل هذا الجزء عند استيراد الملف من server.py
# ==========================================
def run_console_demo():
    print("=== AeroMap - Python Demo ===")

    flight_number = input("Enter your flight number (example: SV123): ")
    flight = search_flight(flight_number)

    if isinstance(flight, dict):
        print("Flight found!")
        print("Airline:", flight["airline"])
        print("From:", flight["from"])
        print("To:", flight["to"])
        print("Gate:", flight["gate"])
    else:
        print(flight)

    crowd_input = input("Enter a sample crowd percentage (0-100): ")
    try:
        percentage = int(crowd_input)
        if 0 <= percentage <= 100:
            print("Crowd status:", check_crowd(percentage))
            print("Route advice:", alternative_route(percentage))
        else:
            print("Please enter a number from 0 to 100.")
    except ValueError:
        print("Please enter a valid whole number.")


if __name__ == "__main__":
    run_console_demo()
