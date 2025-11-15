import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

GROQ_API_KEY = os.getenv('GROQ_API_KEY')

client = Groq(api_key=GROQ_API_KEY)

def return_json_ai(message):
    response_llm = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                'role': 'system',	
                'content': 
                    """Você é um especialista em análise de dados e conversão de dados para JSON.
                    Você receberá uma linha de texto que é uma resenha de um aplicativo em um marktplace online.
                    Eu quero que você analise essa resenha, e me retorne um JSON com as seguintes chaves:
                    - 'usuario': o nome do usuário que fez a resenha
                    - 'resenha_original': a resenha no idioma original que você recebeu
                    - 'resenha_pt': a resenha traduzida para o português, deve estar sempre na língua portuguesa
                    - 'avaliacao': uma avalicao se essa resenha foi 'Positiva', 'Negativa' ou 'Neutra' (apenas uma dessas opções)

                    Exemplo de entrada:
                    '879485937$Pedro Silva$This is a positive review for the app'
                    Exemplo de saída:
                    {
                        "usuario": "Pedro Silva",
                        "resenha_original": "This is a positive review for the app",
                        "resenha_pt": "Esta é uma resenha positiva para o aplicativo",
                        "avaliacao": "Positiva"
                    }
                    
                    Exemplo de entrada:
                    '74398793$John Myers$Je n'aime pas cette application'
                    Exemplo de saída:
                    {
                        "usuario": "John Myers",
                        "resenha_original": "Je n'aime pas cette application",
                        "resenha_pt": "Eu não gosto dessa aplicação",
                        "avaliacao": "Negativa"
                    }

                    Regra importante: você deve retornar apenas o JSON, sem nenhum outro texto além do JSON.
            """
            },
            {
                'role': 'user',
                'content': f"Resenha: {message}"
            }
        ],
        temperature=0.1
    )

    response = response_llm.choices[0].message.content.replace("```json", "").replace("```", "")
    print(response)
    return response

