# text_cleaner.py - Fix common OCR errors in textbook images
import re

class TextCleaner:
    def __init__(self):
        # Common textbook OCR errors and corrections
        self.corrections = {
            # Science/biology terms
            "pholosynthesis": "photosynthesis",
            "photosynthesi s": "photosynthesis",
            "chlor oplast": "chloroplast",
            "chloréplast": "chloroplast",
            "chloroplasts": "chloroplasts",
            "mésophyll": "mesophyll",
            "stroma laméliae": "stroma lamellae",
            "ATPand": "ATP and",
            "NADPHIn": "NADPH. In",
            
            # Common word misreadings
            "thé": "the",
            "whére": "where",
            "hów": "how",
            "whý": "why",
            "procéss": "process",
            "énergy": "energy",
            "reactioms": "reactions",
            "molecules": "molecules",
            "molécules": "molecules",
            "énzymatic": "enzymatic",
            "dépen dent": "dependent",
            "diréctly": "directly",
            
            # Number issues
            "l2": "12",
            "l1": "11",
            "óf": "of",
            
            # Spacing issues
            "lightreactions": "light reactions",
            "darkreactions": "dark reactions",
            "greenleaf": "green leaf",
            "mesophyllcells": "mesophyll cells",
            "incidentlight": "incident light",
        }
        
        # Subject-specific corrections
        self.science_corrections = {
            "H20": "H₂O",
            "C02": "CO₂",
            "O2": "O₂",
            "glucose-C6H1206": "glucose (C₆H₁₂O₆)",
            "wateras": "water as",
            "substrateare": "substrate are",
        }
    
    def clean_text(self, text, subject="Science"):
        """
        Clean OCR text with intelligent corrections
        """
        if not text:
            return ""
        
        # Step 1: Basic cleaning
        text = ' '.join(text.split())  # Remove extra spaces
        text = re.sub(r'\s+', ' ', text)  # Single spaces only
        
        # Step 2: Apply general corrections
        for wrong, correct in self.corrections.items():
            text = text.replace(wrong, correct)
            text = text.replace(wrong.capitalize(), correct.capitalize())
        
        # Step 3: Apply subject-specific corrections
        if subject == "Science":
            for wrong, correct in self.science_corrections.items():
                text = text.replace(wrong, correct)
        
        # Step 4: Fix punctuation
        text = re.sub(r'\.\s*,', '.', text)  # Fix . , issues
        text = re.sub(r'\s+\.', '.', text)  # Fix space before period
        text = re.sub(r',\s+', ', ', text)  # Proper comma spacing
        
        # Step 5: Fix common OCR joins
        text = re.sub(r'(\w)([A-Z])', r'\1 \2', text)  # Add space between words joined
        text = re.sub(r'(\d)([A-Za-z])', r'\1 \2', text)  # Space between number and word
        
        # Step 6: Capitalize sentences
        sentences = re.split(r'[.!?]', text)
        cleaned_sentences = []
        
        for sentence in sentences:
            sentence = sentence.strip()
            if sentence:
                # Capitalize first letter
                if sentence and sentence[0].islower():
                    sentence = sentence[0].upper() + sentence[1:]
                cleaned_sentences.append(sentence)
        
        text = '. '.join(cleaned_sentences) + '.'
        
        # Step 7: Remove obvious OCR garbage
        text = re.sub(r'[^\w\s.,!?\-:()]', '', text)  # Remove weird characters
        text = re.sub(r'\b\w{1,2}\b', '', text)  # Remove single/two letter words (often OCR errors)
        text = ' '.join([word for word in text.split() if len(word) > 2])  # Keep only meaningful words
        
        return text
    
    def extract_main_points(self, text):
        """
        Extract main points from textbook text
        """
        main_points = []
        
        # Look for definition sentences
        definition_patterns = [
            r'[A-Z][^.!?]*?(?:is|are|means|called|known as)[^.!?]*[.!?]',
            r'[A-Z][^.!?]*?(?:process of|how to|why)[^.!?]*[.!?]',
            r'[A-Z][^.!?]*?(?:important|main|key|primary)[^.!?]*[.!?]',
        ]
        
        for pattern in definition_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            main_points.extend(matches)
        
        # If no patterns found, take first few sentences
        if not main_points:
            sentences = re.split(r'[.!?]', text)
            main_points = [s.strip() for s in sentences if 20 < len(s.strip()) < 150][:3]
        
        # Clean up points
        cleaned_points = []
        for point in main_points[:4]:  # Max 4 points
            point = self.clean_point(point)
            if point and len(point) > 10:
                cleaned_points.append(point)
        
        return cleaned_points
    
    def clean_point(self, point):
        """Clean a single point for display"""
        # Remove references like "Figure 11.2"
        point = re.sub(r'\(?Figure \d+\.\d+\)?', '', point)
        point = re.sub(r'\(?Chapter \d+\)?', '', point)
        
        # Remove bullet markers
        point = re.sub(r'^[•\-*]\s*', '', point)
        
        # Clean up
        point = point.strip()
        point = re.sub(r'\s+', ' ', point)
        
        return point

# Usage example
if __name__ == "__main__":
    cleaner = TextCleaner()
    
    # Example OCR text (similar to what you're getting)
    bad_ocr = """136 reaction but description ofa multistep process called pholosynthesis. Con you tell about why twelve moléctiles of tinker, pis substr 'inthe equation given above 11.3 Where does Photosynthesis take Place? You would of course answer: in 'the green leaf or 'in the chloroplasts, based on what you earlier read in Chapter 8. Photosynthesis does take place in the green leaves of plants but it does so also in other green parts. The membrane system is responsible for trapping the light energy and also for the synthesis of ATP and NADPH. In stroma, enzymatic reactions synthesise sugar. The former set of reactions, since they are directly light driven are called light reactions (photochemical reactions). The latter are not directly light driven but are dependent on the products of light reactions."""
    
    print("📝 DIRTY OCR TEXT:")
    print(bad_ocr[:300] + "...")
    
    print("\n✨ CLEANED TEXT:")
    cleaned = cleaner.clean_text(bad_ocr, "Science")
    print(cleaned[:300] + "...")
    
    print("\n🎯 MAIN POINTS:")
    points = cleaner.extract_main_points(cleaned)
    for i, point in enumerate(points, 1):
        print(f"{i}. {point}")