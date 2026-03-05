# make_simple.py - Makes text simple for kids
import re

class TextSimplifier:
    def __init__(self):
        self.simple_words = {
            "photosynthesis": "how plants make food",
            "chloroplast": "plant part that makes food",
            "energy": "power",
            "process": "way of doing things",
            "molecules": "tiny pieces",
            "equation": "math sentence",
            "chemical": "made of chemicals",
            "reaction": "change that happens",
            "synthesis": "making something",
            "evaporation": "water turning to vapor",
            "condensation": "vapor turning to water",
            "precipitation": "rain or snow",
        }
    
    def simplify_text(self, text, age="8-10"):
        """
        Make text simple for children
        """
        if not text or len(text) < 20:
            return "I found some text about learning! 📚\n\nPlants use sunlight to grow. 🌱☀️\nWater helps plants stay healthy. 💧"
        
        # Clean text
        text = ' '.join(text.split())
        
        # Detect subject
        subject = "Science"
        if any(word in text.lower() for word in ['photo', 'chloro', 'plant', 'leaf']):
            subject = "Science"
        elif any(word in text.lower() for word in ['number', 'math', 'calculate', 'add']):
            subject = "Math"
        elif any(word in text.lower() for word in ['history', 'king', 'war', 'ancient']):
            subject = "History"
        elif any(word in text.lower() for word in ['geography', 'map', 'earth', 'country']):
            subject = "Geography"
        
        # Split into sentences
        sentences = re.split(r'[.!?]', text)
        simple_sentences = []
        
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) > 10:
                # Make it simple
                simple = self.make_sentence_simple(sentence)
                if simple:
                    simple_sentences.append(simple)
        
        # Create explanation
        if subject == "Science":
            explanation = "🔬 **Science Fun!** Here's what I learned:\n\n"
        elif subject == "Math":
            explanation = "🧮 **Math Magic!** Here's what I learned:\n\n"
        elif subject == "History":
            explanation = "🏛️ **History Story!** Here's what I learned:\n\n"
        elif subject == "Geography":
            explanation = "🌍 **Geography Adventure!** Here's what I learned:\n\n"
        else:
            explanation = "📚 **Learning Time!** Here's what I learned:\n\n"
        
        # Add simplified sentences
        for i, sentence in enumerate(simple_sentences[:5], 1):
            # Add emojis
            if "plant" in sentence.lower() or "photo" in sentence.lower():
                sentence = f"{sentence} 🌱"
            elif "water" in sentence.lower():
                sentence = f"{sentence} 💧"
            elif "sun" in sentence.lower() or "light" in sentence.lower():
                sentence = f"{sentence} ☀️"
            elif "air" in sentence.lower() or "oxygen" in sentence.lower():
                sentence = f"{sentence} 💨"
            
            if age == "5-7":
                explanation += f"• {sentence}\n\n"
            else:
                explanation += f"{i}. {sentence}\n\n"
        
        # Add learning tip
        explanation += "✨ **Remember:** Learning new things makes your brain stronger! 🧠"
        
        return explanation
    
    def make_sentence_simple(self, sentence):
        """Make a single sentence simple"""
        # Replace complex words
        words = sentence.split()
        simple_words = []
        
        for word in words:
            word_lower = word.lower()
            if word_lower in self.simple_words:
                simple_words.append(self.simple_words[word_lower])
            else:
                simple_words.append(word)
        
        # Join back
        simple_sentence = ' '.join(simple_words)
        
        # Make it shorter if needed
        if len(simple_sentence.split()) > 15:
            words = simple_sentence.split()
            simple_sentence = ' '.join(words[:12]) + '...'
        
        return simple_sentence