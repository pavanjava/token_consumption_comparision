from textwrap import dedent

import anthropic
from dotenv import load_dotenv, find_dotenv
from toon_util import get_commerce_validation_data, get_movie_validation_data, get_mini_movie_validation_data, get_mini_commerce_validation_data

load_dotenv(find_dotenv())

client = anthropic.Anthropic()
data, toon_data = get_mini_commerce_validation_data()

message = client.messages.create(
    model="claude-sonnet-4-5-20250929",  # Replace with your desired model
    max_tokens=100,
    messages=[
        {"role": "user", "content": dedent(
            f"""
            {toon_data}
            Given the data, What is the sale price of the item? Just give the price nothing else.
            """
        )},
    ]
)

input_tokens = message.usage.input_tokens
output_tokens = message.usage.output_tokens
total_tokens = input_tokens + output_tokens

print(f"Assistant: {message.content[0].text}")
print(f"Total Tokens consumed: {total_tokens}")
