from openai import OpenAI
from django.conf import settings


def gerar_conteudo_com_ia(title_movie):
    client = OpenAI(api_key=settings.OPENAI_API_KEY)

    response = client.chat.completions.create(
        model="gpt-4o-mini", 
        messages=[
            {
                "role": "system",
                "content": (
                    "Você é um assistente que preenche dados de filmes e séries."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Quero que você preencha os dados estruturados baseados no"
                    f" nome do filme: {title_movie}"
                ),
            },
        ],
    )

    return response.choices[0].message.content