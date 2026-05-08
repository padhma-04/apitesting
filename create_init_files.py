import os

# List of folders where __init__.py should be created
folders = [
    "config",
    "utils",
    "domains",
    "domains/banking",
    "domains/healthcare",
    "domains/ecommerce",
    "domains/education",
    "domains/auth",
    "domains/weather",
    "domains/social_media"
]

# Create __init__.py inside each folder
for folder in folders:
    init_file = os.path.join(folder, "__init__.py")

    with open(init_file, "w") as file:
        pass

print("__init__.py files created successfully!")