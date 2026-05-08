import os

# Main folders
folders = [
    "domains",
    "utils",
    "config",
    "logs",
    "reports",
    "test_cases"
]

# Domain subfolders
domain_folders = [
    "domains/banking",
    "domains/healthcare",
    "domains/ecommerce",
    "domains/education",
    "domains/auth",
    "domains/weather",
    "domains/social_media"
]

# Create main folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Create domain folders
for folder in domain_folders:
    os.makedirs(folder, exist_ok=True)

print("Project folders created successfully!")