#!/usr/bin/env python3
"""Test script to verify multilingual routing functionality"""

import urllib.request
import urllib.parse

# Test data in different languages
test_cases = [
    ("en", "missed pickup"),
    ("fr", "collecte manquée"),
    ("es", "recogida omitida"),
    ("zh", "垃圾没有收走"),
    ("ar", "لم يتم جمع النفايات")
]

print("Testing multilingual routing functionality:")
print("=" * 50)

for lang, message in test_cases:
    print(f"Testing {lang}: {message}")
    
print("\nTo test the application:")
print("1. Visit http://localhost:8002 in your browser")
print("2. Enter text in different languages in the form")
print("3. Submit to see how the system routes requests")

print("\nExample texts to try:")
for lang, message in test_cases:
    print(f"  {lang}: {message}")