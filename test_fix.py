# test_fix.py - Test the fix
from text_reader import read_image_text

# Your problematic text
bad_text = """136 reaction but description ofa multistep process called pholosynthesis. Con you tell about why twelve moléctiles of tinker, pis substr 'inthe equation given above"""

print("❌ BAD OCR:")
print(bad_text)

print("\n✅ MANUAL CLEANING:")
# Simple cleaning
text = bad_text
fixes = [
    ("pholosynthesis", "photosynthesis"),
    ("moléctiles", "molecules"),
    ("tinker", "water"),
    ("pis substr", "as substrate"),
    ("con you", "can you"),
]

for wrong, correct in fixes:
    text = text.replace(wrong, correct)

print(text)

print("\n🎯 WHAT IT SHOULD SAY:")
print("Photosynthesis is a multistep process. Can you explain why twelve molecules of water as substrate are used in the equation?")