from generator import generate_copy

product = input("Product Name: ")
description = input("Description: ")
platform = input("Platform: ")
tone = input("Tone: ")

temperature = float(input("Temperature: "))
top_p = float(input("Top P: "))

result = generate_copy(
    product,
    description,
    platform,
    tone,
    temperature,
    top_p
)

print(result)