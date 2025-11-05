#!/usr/bin/env python3
"""
GIF Responder - Get 5 perfect reaction GIFs for any situation
"""

import os
import sys
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Giphy API configuration
GIPHY_API_KEY = os.getenv('GIPHY_API_KEY')
GIPHY_SEARCH_URL = 'https://api.giphy.com/v1/gifs/search'


def search_gifs(situation, limit=5):
    """
    Search for reaction GIFs based on the situation.

    Args:
        situation (str): Description of the situation
        limit (int): Number of GIFs to return (default: 5)

    Returns:
        list: List of GIF dictionaries with url, title, and preview
    """
    if not GIPHY_API_KEY:
        print("❌ Error: GIPHY_API_KEY not found in environment variables")
        print("Please create a .env file with your Giphy API key")
        print("Get your free API key at: https://developers.giphy.com/")
        sys.exit(1)

    # Enhance the search query with reaction-focused terms
    search_query = f"{situation} reaction"

    params = {
        'api_key': GIPHY_API_KEY,
        'q': search_query,
        'limit': limit,
        'rating': 'g',  # Keep it family-friendly
        'lang': 'en'
    }

    try:
        response = requests.get(GIPHY_SEARCH_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        gifs = []
        for gif in data.get('data', []):
            gifs.append({
                'title': gif.get('title', 'Untitled'),
                'url': gif.get('url'),
                'gif_url': gif['images']['original']['url'],
                'preview': gif['images']['downsized_medium']['url']
            })

        return gifs

    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching GIFs: {e}")
        sys.exit(1)


def display_gifs(gifs, situation):
    """
    Display the found GIFs in a nice format.

    Args:
        gifs (list): List of GIF dictionaries
        situation (str): The original situation
    """
    print("\n" + "="*70)
    print(f"🎬 Perfect Reaction GIFs for: '{situation}'")
    print("="*70 + "\n")

    if not gifs:
        print("😕 No GIFs found for this situation. Try a different description!")
        return

    for i, gif in enumerate(gifs, 1):
        print(f"{i}. {gif['title']}")
        print(f"   🔗 View: {gif['url']}")
        print(f"   📎 Direct GIF: {gif['gif_url']}")
        print()


def main():
    """Main function to run the GIF responder."""
    print("""
╔═══════════════════════════════════════════════════════════════╗
║                      🎭 GIF RESPONDER 🎭                      ║
║          Describe a situation → Get 5 perfect GIFs!          ║
╚═══════════════════════════════════════════════════════════════╝
    """)

    # Get situation from command line or prompt
    if len(sys.argv) > 1:
        situation = ' '.join(sys.argv[1:])
    else:
        print("💬 Describe the situation (or press Ctrl+C to exit):")
        try:
            situation = input("   → ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n👋 Goodbye!")
            sys.exit(0)

    if not situation:
        print("❌ Please provide a situation description!")
        sys.exit(1)

    print(f"\n🔍 Searching for perfect reaction GIFs...")

    # Search for GIFs
    gifs = search_gifs(situation)

    # Display results
    display_gifs(gifs, situation)

    print("="*70)
    print("✨ Enjoy your perfect reaction GIFs! ✨")
    print("="*70 + "\n")


if __name__ == '__main__':
    main()
