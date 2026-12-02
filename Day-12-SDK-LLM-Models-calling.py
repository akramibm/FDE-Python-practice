# What is SDK
# SDK is caollection of tool and libraries and functions provided by a company to help developres use to interact with their services and products. SDKs are used to build applications for specific platforms or frameworks. For example, if you want to develop an application for Android, you would use the Android SDK which provides you with the necessary tools and libraries to build Android applications.


# SDK stands fro Software Development Kit
# Suppose we want to communicate with Gemini AI from Python. We don't need to develop all the communication logic from scratch.Google provides a ready-made SDK called Google GenAI, We install that SDK using pip, import it into Python, create a client and call ready-made methods.That's the main purpose of an SDK: making developers' work easier by providing ready-made tools and functions.

#Google provides a Python SDK called google-genai. -->pip install google-genai --> from google import genai

from google import genai
 
client = genai.Client(api_key="")

interaction = client.interactions.create(
    model="gemini-3.1-flash-lite", 
    input="current weather please in hyderbad?",
)

print(interaction.output_text)

interaction1 = client.interactions.create(
    model="gemini-3.1-flash-lite",
    input="What is AWS in one line?",
)
print(interaction1.output_text)

interaction2 = client.interactions.create(
    model="gemini-3.1-flash-lite",
    input="What is Python in one line?",
)
print(interaction2.output_text)

interaction3 = client.interactions.create(
    model="gemini-3.1-flash-lite", 
    input="What is Java in one line?"
)
print(interaction3.output_text)

#now with help of functions

from google import genai
client = genai.Client(api_key="")

def AI_Prompt(prompt):
    interaction5 = client.interactions.create(
        model="gemini-3.1-flash-lite", 
        input=prompt
    )
    return interaction5.output_text

current_weather = AI_Prompt("current weather please in Bangalore?")
print(current_weather)

result1 = AI_Prompt("what is python in one line?")
result2 = AI_Prompt("what is java in one line?")
result3 = AI_Prompt("what is aws in one line?")
print(result1)
print(result2)
print(result3)

from google import genai

client = genai.Client(api_key="")

models= client.models.list()
for model in models:
    print(model.name)

    


