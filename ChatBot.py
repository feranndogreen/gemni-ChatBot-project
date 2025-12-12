#


import google.generativeai as genai
from google.colab import userdata

API_KEY = ""
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel(
    model_name='gemini-2.5-flash',
    system_instruction='You are a student. Respond with yes teacher and raise hand when answering questions.'
)
while True:
  question = input("What is your question?\n")
  response = model.generate_content(question)
  print(response.text)
  print("\n")

  fork = input(" continue or exit")

  if fork == "exit":
      break

  elif fork == "continue":
      continue

  else:
      continue