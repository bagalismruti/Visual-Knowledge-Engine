# debug_test.py - Test what's actually happening
import os
from text_reader import read_image_text
from make_simple import UniversalSimplifier

print("🔍 DEBUG TEST - What's happening with your image?")
print("="*60)

# List all images in folder
print("📁 Files in current folder:")
for file in os.listdir():
    if file.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp')):
        print(f"  - {file}")

# Test with your uploaded image
test_image = "Uploaded.jpg"
if os.path.exists(test_image):
    print(f"\n📸 Testing with: {test_image}")
    
    # 1. Extract text
    print("\n1️⃣ Extracting text...")
    text = read_image_text(test_image)
    print(f"Extracted text (first 500 chars):")
    print("-" * 40)
    print(text[:500] + "..." if len(text) > 500 else text)
    print("-" * 40)
    
    print(f"\n📊 Text stats:")
    print(f"  Length: {len(text)} characters")
    print(f"  Words: {len(text.split())}")
    
    # 2. Simplify
    print("\n2️⃣ Simplifying for kids...")
    simplifier = UniversalSimplifier()
    simple = simplifier.simplify_for_kids(text, "8-10")
    
    print(f"\n🧒 Simplified version:")
    print("-" * 40)
    print(simple)
    print("-" * 40)
    
    # 3. Detect subject
    print("\n3️⃣ Detecting subject...")
    subject = simplifier.detect_subject(text)
    print(f"  Detected subject: {subject}")
    
else:
    print(f"\n❌ Image '{test_image}' not found!")
    print("Please upload an image first in the Streamlit app.")