from langchain_chroma.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from langchain.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

CAMINHO_DB = "db"

prompt_template = """
Responda a pergunta do usuário:
{pergunta}

com base nessas informações abaixo:
{base_conhecimento}
"""

def perguntar():
    pergunta = input("Escreva sua pergunta: ")

    # Cria o gerador de “embeddings” da OpenAI, que transforma textos em vetores.
    funcao_embedding = OpenAIEmbeddings()

    # Cria o banco de dados vetorial na pasta “db” e usa a função que 
    # transforma textos em vetores.
    db = Chroma(persist_directory=CAMINHO_DB, embedding_function=funcao_embedding)

    # Procura na base os textos mais parecidos com a pergunta do usuário 
    # e traz os 4 melhores resultados.
    resultados = db.similarity_search_with_relevance_scores(pergunta, k=4)

    # Se não veio nada ou o 1º item tem relevância < 0.7, informa que não 
    # há base suficiente e encerra a função.
    if len(resultados) == 0 or resultados[0][1] < 0.7:
        print("Não encontrei alguma informação relevante na base.")
        return

    # Lista para acumular os conteúdos de cada documento.
    textos_resultado = []

    # Itera sobre os (documento, score) retornados. Extrai o texto do 
    # documento (campo page_content). Adiciona o texto à lista textos_resultado.
    for resultado in resultados:
        texto = resultado[0].page_content
        textos_resultado.append(texto)

    # Junta os trechos com um separador visual.
    base_conhecimento = "\n\n----\n\n".join(textos_resultado)

    # Cria um template de prompt de chat a partir do texto.
    prompt = ChatPromptTemplate.from_template(prompt_template)

    # Preenche o template com os valores reais da pergunta 
    # feita e da base de conhecimento recuperada.
    prompt = prompt.invoke({"pergunta":pergunta, "base_conhecimento":base_conhecimento})

    # Cria a instância do modelo de chat da OpenAI (padrão).
    modelo = ChatOpenAI()
    
    # Envia o prompt ao modelo e pega apenas o conteúdo textual.
    texto_resposta = modelo.invoke(prompt).content

    # Imprime a resposta final para o usuário.
    print("Resposta da IA:", texto_resposta)

# Executa a função quando o script é rodado.
perguntar()

