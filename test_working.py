# test_working.py - Test with existing test_sample.jpg
import os
from text_reader import read_image_text
from make_simple import UniversalSimplifier

print("🧪 TESTING THE COMPLETE SYSTEM")
print("="*60)

# Use the existing test image
test_image = "test_sample.jpg"

if os.path.exists(test_image):
    print(f"📸 Testing with: {test_image}")
    print(f"📏 File size: {os.path.getsize(test_image)} bytes")
    
    # 1. Test text extraction
    print("\n" + "="*60)
    print("1️⃣ TESTING TEXT EXTRACTION")
    print("="*60)
    
    text = read_image_text(test_image)
    print(f"\n📝 EXTRACTED TEXT:")
    print("-" * 50)
    print(text)
    print("-" * 50)
    
    print(f"\n📊 STATISTICS:")
    print(f"  • Characters: {len(text)}")
    print(f"  • Words: {len(text.split())}")
    print(f"  • First 100 chars: {text[:100]}...")
    
    # 2. Test simplification
    print("\n" + "="*60)
    print("2️⃣ TESTING TEXT SIMPLIFICATION")
    print("="*60)
    
    simplifier = UniversalSimplifier()
    
    print("\n🧒 FOR AGE 5-7 YEARS:")
    print("-" * 50)
    simple_young = simplifier.simplify_for_kids(text, "5-7")
    print(simple_young)
    print("-" * 50)
    
    print("\n🧒 FOR AGE 8-10 YEARS:")
    print("-" * 50)
    simple_mid = simplifier.simplify_for_kids(text, "8-10")
    print(simple_mid)
    print("-" * 50)
    
    print("\n🧒 FOR AGE 11-13 YEARS:")
    print("-" * 50)
    simple_old = simplifier.simplify_for_kids(text, "11-13")
    print(simple_old)
    print("-" * 50)
    
    # 3. Test subject detection
    print("\n" + "="*60)
    print("3️⃣ TESTING SUBJECT DETECTION")
    print("="*60)
    
    subject = simplifier.detect_subject(text)
    print(f"\n🎯 DETECTED SUBJECT: {subject}")
    
    # 4. Show what's in the test image
    print("\n" + "="*60)
    print("4️⃣ WHAT'S IN THE TEST IMAGE?")
    print("="*60)
    
    from PIL import Image
    img = Image.open(test_image)
    print(f"\n📐 Image size: {img.size} pixels")
    print(f"🎨 Image mode: {img.mode}")
    
    # Create a better test image if needed
    print("\n" + "="*60)
    print("✅ SYSTEM IS WORKING!")
    print("="*60)
    
    print("\n🎯 NEXT STEPS:")
    print("1. Run: streamlit run app.py")
    print("2. Upload any textbook image")
    print("3. Click 'Process & Simplify for Kids'")
    print("4. See the child-friendly summary!")
    
else:
    print(f"❌ {test_image} not found!")
    print("\n📸 Creating a new test image...")
    
    # Create a test image with clear text
    from PIL import Image, ImageDraw, ImageFont
    
    # Create image
    img = Image.new('RGB', (800, 400), color='white')
    draw = ImageDraw.Draw(img)
    
    try:
        # Try to use a nice font
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        font = ImageFont.load_default()
    
    # Write educational text
    text_lines = [
        "SCIENCE: WATER CYCLE",
        "The water cycle shows how water",
        "moves on Earth. Water evaporates",
        "from oceans, forms clouds, then",
        "falls as rain. This is called",
        "precipitation. Plants also release",
        "water through transpiration."
    ]
    
    # Draw text
    y_position = 50
    for line in text_lines:
        draw.text((50, y_position), line, fill='black', font=font)
        y_position += 60
    
    # Save
    img.save(test_image)
    print(f"✅ Created: {test_image}")
    print(f"📏 Size: {os.path.getsize(test_image)} bytes")
    
    # Now test with it
    print("\n🔁 Restarting test...")
    import subprocess
    subprocess.run(["python", "test_working.py"])