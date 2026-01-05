#!/usr/bin/env python3
"""API Versioning Ouija Board - When documentation is just a suggestion."""

import random
import sys
from datetime import datetime

class APIOuija:
    """Spiritual guidance for your API integration journey."""
    
    def __init__(self):
        self.versions = ['v1', 'v2', 'v3', 'beta', 'alpha', 'latest', 'deprecated']
        self.methods = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'OPTIONS', 'HEAD']
        self.responses = [200, 201, 400, 401, 403, 404, 500, 503]
        
    def divine_version(self):
        """Let the spirits decide which version you should use."""
        # The spirits are fickle - sometimes they give clear answers
        if random.random() < 0.3:
            return "v2"  # The most common "correct" answer
        elif random.random() < 0.5:
            return random.choice(self.versions)
        else:
            # Sometimes the spirits are drunk
            return f"v{random.randint(1, 99)}"
    
    def predict_response(self):
        """What will the API actually return? Nobody knows!"""
        code = random.choice(self.responses)
        messages = {
            200: "Success! (Probably)",
            404: "Endpoint moved to another dimension",
            500: "Our bad, but it's your problem now",
            401: "You need a token from a meeting you missed in 2019"
        }
        return code, messages.get(code, "¯\\_(ツ)_/¯")
    
    def suggest_method(self):
        """The 'right' HTTP method is whatever works today."""
        method = random.choice(self.methods)
        if method == 'DELETE':
            return f"{method} (Good luck!)"
        return method
    
    def consult(self):
        """Perform the sacred ritual of API discovery."""
        print("\n🔮 API Versioning Ouija Board 🔮")
        print("=" * 40)
        print(f"Consultation time: {datetime.now().strftime('%H:%M:%S')}")
        print()
        
        version = self.divine_version()
        print(f"📦 Recommended version: {version}")
        print(f"📤 Suggested method: {self.suggest_method()}")
        
        code, msg = self.predict_response()
        print(f"📡 Predicted response: {code} - {msg}")
        
        print("\n💡 Wisdom: " + random.choice([
            "Try v2, everyone loves v2",
            "Add ?format=json to everything",
            "The real API was the friends we made along the way",
            "Check Stack Overflow from 2016",
            "It's probably CORS"
        ]))
        print("=" * 40)

if __name__ == "__main__":
    ouija = APIOuija()
    
    if len(sys.argv) > 1 and sys.argv[1] == "--help":
        print("Usage: python api_ouija.py")
        print("Ask the spirits which API version to use when docs lie")
        sys.exit(0)
    
    try:
        input("Press Enter to consult the spirits...")
        ouija.consult()
    except KeyboardInterrupt:
        print("\n\n👻 The spirits have left the building")
