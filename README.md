# Window Manufacturing CLI App

## Overview

This is a simple command-line application for calculating window manufacturing dimensions based on user input.

The program allows the user to enter window parameters and automatically calculates all required component dimensions, including frame, glass, and structural parts.

It also supports dynamic special requests, which can modify the output without hardcoding specific rules.

## Features

- CLI-based interactive input
- Supports two window types:
  - A – single window
  - TA – double window
- Calculates:
  - Frame dimensions
  - Glass dimensions
  - Vertical parts (ÜH, AH, VERT)
  - Frame parts
  - Glass strips
- Handles invalid input (e.g. negative dimensions)
- Supports dynamic special requests (free text input)

## How to Run

Run the application:

python3 app.py

Then enter the required parameters:
- Window type (A or TA)
- Width (mm)
- Height (mm)
- TK (thickness)
- Hand (P or V)
- Special request (optional)

## Example Input

Window type: A  
Width: 1000  
Height: 1200  
TK: 5  
Hand: V  
Special request: ilma liistudeta  

## Example Output

Frame:
  Width: 914 mm
  Height: 1104 mm

Glass:
  Width: 814 mm
  Height: 1004 mm

Vertical parts:
  ÜH: 814 mm
  AH: 1150 mm
  VERT: 828 mm

## Calculation Logic

Type A:

Frame:
- L = width - 86
- H = height - 96

Glass:
- L = frame_L - 100
- H = frame_H - 100

Vertical parts:
- ÜH = L - 100
- AH = K - 50
- VERT = L - 86

Frame parts:
- ÜH = L - 86
- AH = K - 96
- VERT = L - 86

Glass strips:
- HOR = L - 86 - 100 + 4
- VERT = K - 96 - 100 + 4

## Special Requests

The application supports simple natural language input.

If the user input contains words like "ilma" and "liist", then glass strips are removed from the output.

This is handled dynamically and not hardcoded for a single exact phrase.

## Notes

- Invalid (negative) dimensions are rejected
- All calculations are done in millimeters
- The program is intended for learning purposes and simulates real manufacturing logic
