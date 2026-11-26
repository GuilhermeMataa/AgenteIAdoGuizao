from models import llm_gpt, llm_gemini
 
resposta = llm_gpt.invoke("Explique o que é um LLM em uma frase.")
print(f'GPT: {resposta.content}')
print("==========================")

resposta = llm_gemini.invoke("Explique o que é um LLM em uma frase.")
print(f'Gemini: {resposta.text}')
