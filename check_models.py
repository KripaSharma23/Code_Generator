from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("groq_key"))

models = client.models.list()

for model in models.data:
    print(model.id)