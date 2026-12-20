#!/usr/bin/env python3

import os

# Define the funny one-line review
review = "My alarm clock is so rude it yells 'Rise and shine!' like a drill sergeant with a megaphone."

# Ensure /output directory exists
output_dir = "/output"
os.makedirs(output_dir, exist_ok=True)

# Write the review to /output/entry.txt
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(review)

print("Wrote entry to /output/entry.txt")