# Projeto RAG - Minoxidil

### Visão Geral

Este projeto é um sistema de Perguntas e Respostas (Q&A) que utiliza a arquitetura RAG (Retrieval-Augmented Generation). O objetivo é permitir que os usuários façam perguntas em linguagem natural sobre o medicamento Minoxidil e recebam respostas precisas e contextualizadas, baseadas em um guia detalhado em formato PDF.

O sistema funciona em duas etapas principais:

1 - Criação da Base de Conhecimento: Um script processa o documento PDF "Minoxidil_ Guia Completo e Detalhado.pdf". Ele divide o texto em segmentos menores (chunks), transforma esses segmentos em vetores numéricos (embeddings) e os armazena em um banco de dados vetorial (ChromaDB).

2 - Consulta e Geração de Resposta: Quando um usuário faz uma pergunta, o sistema converte a pergunta em um vetor e busca os segmentos mais relevantes no banco de dados vetorial. Em seguida, esses segmentos, juntamente com a pergunta original, são enviados para um modelo de linguagem da OpenAI, que gera uma resposta coesa e baseada nas informações recuperadas.

---

### Estrutura do Projeto

O projeto é composto pelos seguintes arquivos e diretórios:

- main.py: O script principal da aplicação. Ele é responsável por receber a pergunta do usuário, buscar informações relevantes no banco de dados vetorial e usar a API da OpenAI para gerar a resposta final.

- ciar_db.py: Um script utilitário usado para criar e persistir o banco de dados vetorial. Ele lê os arquivos PDF de uma pasta, processa o texto e alimenta a base de dados.

- requirements.txt: Lista todas as bibliotecas Python necessárias para executar o projeto. 

- Minoxidil_ Guia Completo e Detalhado.pdf: A fonte de conhecimento utilizada pelo sistema. 

- /base: Diretório onde os documentos PDF devem ser colocados para a criação da base de conhecimento.

- /db: Diretório onde o ChromaDB armazena os dados do banco de dados vetorial.

---

### Como Usar

Siga os passos abaixo para configurar e executar o projeto.

1 - Pré-requisitos

- Python 3.8 ou superior.
- Uma chave de API da OpenAI.

2 - Instalação

- Clone o repositório:

```Bash
git clone https://seu-repositorio-aqui/RAG-Minoxidil.git
cd RAG-Minoxidil
```

- Instale as dependências:

Crie um ambiente virtual (recomendado) e instale as bibliotecas listadas no requirements.txt.

```Bash
python -m venv venv
source venv/bin/activate  # No Windows, use `venv\Scripts\activate`
pip install -r requirements.txt
```

3 - Configuração

- Configure a chave da API:

Crie um arquivo chamado .env na raiz do projeto e adicione sua chave da API da OpenAI:

```Bash
OPENAI_API_KEY="sk-sua-chave-secreta-aqui"
```

- Adicione os documentos:

Crie uma pasta chamada base na raiz do projeto e coloque o arquivo Minoxidil_ Guia Completo e Detalhado.pdf dentro dela.

4 - Crie a Base de Conhecimento

Antes de executar a aplicação principal, você precisa criar o banco de dados vetorial. Execute o script ciar_db.py:

```Bash
python ciar_db.py
```

Este script irá processar o PDF na pasta base, gerar os embeddings e salvá-los em uma nova pasta chamada db. Você só precisa executar este passo uma vez, ou sempre que atualizar os documentos na pasta base.

5 - Execute a Aplicação

Com a base de dados criada, você pode iniciar o programa principal para fazer perguntas:

```Bash
python main.py
```

O terminal exibirá a seguinte mensagem:

```Bash
Escreva sua pergunta:
```

Digite sua pergunta sobre Minoxidil e pressione Enter. O sistema buscará as informações relevantes e a IA gerará uma resposta com base nelas.

Exemplo de pergunta:

```Bash
Escreva sua pergunta: O que é o efeito shedding do minoxidil?
```

Exemplo de resposta:

```Bash
Resposta da IA: O "efeito shedding" é um aumento temporário na queda de cabelo que pode ocorrer entre 2 a 6 semanas após iniciar o tratamento com minoxidil. Embora possa ser alarmante, é considerado um sinal positivo de que o medicamento está funcionando, pois ele acelera o ciclo capilar, fazendo com que os folículos em fase de repouso liberem seus fios para dar lugar a novos fios em fase de crescimento.
```