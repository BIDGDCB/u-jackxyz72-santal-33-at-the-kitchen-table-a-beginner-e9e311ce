"""Santal 33 at the Kitchen Table — writes the entry text to /output/entry.txt."""
import os

TEXT = "Santal-Style No.33 (100g batch)\nWeigh: perfumer's alcohol 81.0g; sandalwood oil 6.0g; cedarwood oil 3.0g; ambroxan 10% in alcohol 3.0g; cypriol oil (papyrus-like) 2.0g; leather accord 1.7g; iris/orris accord 1.3g; cardamom oil 1.2g; violet accord 0.8g. Total 100.0g.\n1) In a clean glass bottle, add leather, iris, violet and cardamom; swirl.\n2) Add sandalwood, cedar, cypriol and ambroxan solution; swirl 1 minute.\n3) Pour in alcohol slowly, cap tightly, shake gently 30 seconds.\n4) Label with date. Macerate in a cool dark cupboard 4-6 weeks, shaking weekly; it softens and turns creamy-woody. Optional: chill 24h, coffee-filter into a spray bottle.\nSafety: flammable; keep from flames/eyes. Patch test first: one spray on inner elbow, wait 24-48h; do not use if red, itchy or sore. Stop if irritation occurs."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
