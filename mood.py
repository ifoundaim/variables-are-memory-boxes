import argparse

parser = argparse.ArgumentParser(description="How I feel today")
parser.add_argument("--name", default="I", help="Name (default: I)")
parser.add_argument("--mood", default="calm", help="Mood (default: calm)")
parser.add_argument("--energy", help="Energy level (optional)")

args = parser.parse_args()

if args.energy:
    print(f"Today {args.name} feel {args.mood} and {args.energy}.")
else:
    print(f"Today {args.name} feel {args.mood}.")
