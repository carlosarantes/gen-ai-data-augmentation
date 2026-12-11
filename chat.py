import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPEN_AI_KEY")

client = OpenAI(api_key=api_key)


#print(client.audio)
#print(client.chat)
#print(client.completions)
#print(client.batches)
#print(client.containers)
#print(client.content_provenance_checks)
#print(client.conversations)
#print(client.decisions)
#print(client.responses)


response = client.responses.create(
    model="gpt-6.2-astra",
    input=[
        {
            "role": "developer",
            "content": [
                {
                    "type": "input_text",
                    "text": "Dado uma conversa a ser iniciada no tinder continue a conversa. O perfil da garota: 27 anos, gosta de livros de poesia, pensamento politico centro esquerda e gosta de animes e desenhos classicos, detesta funk e gosta de metal/rock classico. Simule uma conversa completa com mais ou menos 10 mensagens trocadas cada um"
                },
                {
                    "type": "input_text",
                    "text": "Eu: Ola Fernanda"
                },
                {
                    "type": "input_text",
                    "text": "Fernanda: Oi :)"
                },
            ],
        }
    ],
)


print(response.output_text )