# # Calling opeanai API using SDK and LLM models

# OpenAI provides an official Python SDK called openai. -->pip install openai --> from openai import OpenAI

#example of calling OpenAI API using SDK and LLM models


from openai import OpenAI
import os
client = OpenAI(
    #api_key="",
    base_url="https://api.groq.com/openai/v1",
)

response = client.responses.create(
    input="Expalin what is GCP in one line?",
    model="openai/gpt-oss-20b",
)
print(response.output_text)

#example of calling OpenAI API using SDK and LLM models with functions

from openai import OpenAI
import os
client = OpenAI(
    api_key="",
    base_url="https://api.groq.com/openai/v1",
)

def AI_Prompt(prompt):
    response = client.responses.create(
        input=prompt,
        model="openai/gpt-oss-20b",
    )
    return response.output_text 
ask = AI_Prompt("Who won FiFA world cup in 2026")
print(ask)
