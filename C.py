import random
import string

words = [
    "nova", "shadow", "pixel", "cyber", "orbit",
    "flux", "zenith", "frost", "echo", "astro",
    "cloud", "nexus", "phantom", "neon", "wolf"
]

def generate_username():
    word1 = random.choice(words)
    word2 = random.choice(words)
    number = random.randint(10, 9999)

    return f"{word1}{word2}{number}"

for i in range(20):
    print(generate_username())
