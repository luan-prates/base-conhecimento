---
tipo: material
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Lendo diferentes tipos de arquivos"
aula: 8
titulo: "Quiz – Lendo diferentes tipos de arquivo"
duracao: ""
status: material
conteudo_id: 62455
video_id: ""
temas: []
---

# Quiz – Lendo diferentes tipos de arquivo

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Lendo diferentes tipos de arquivos](da34-m03-lendo-diferentes-tipos-de-arquivos.md)

← [Lendo e Escrevendo Arquivos XML](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a07-lendo-e-escrevendo-arquivos-xml.md) · [Finalização](../m04-encerramento/da34-m04-a01-finalizacao.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual a principal vantagem de usar with open() para abrir arquivos em Python?**

- Ele permite acessar arquivos sem precisar indicar o caminho completo.
- Ele garante que o arquivo será fechado automaticamente após o uso.
- Ele reduz o consumo de memória ao processar arquivos.
- Ele é o único método disponível para abrir arquivos de texto.

**2. Qual a principal diferença entre json.dumps() e json.dump()?**

- json.dumps() só pode ser usado para arquivos grandes, enquanto json.dump() lida com arquivos pequenos.
- json.dumps() salva JSON em um arquivo, enquanto json.dump() retorna uma string JSON.
- Ambos fazem a mesma coisa, apenas com nomes diferentes.
- json.dumps() retorna uma string JSON, enquanto json.dump() salva JSON em um arquivo.

**3. Para ler um arquivo Excel em Python usando pandas, utilizamos a função __________.**

- pd.open_excel()
- pd.read_xlsx()
- pd.read_excel()
- pd.load_excel()

**4. O que será impresso ao executar o código abaixo? import pickle dados = {"nome": "Ana", "idade": 25} with open("dados.pkl", "wb") as arquivo: pickle.dump(dados, arquivo) with open("dados.pkl", "rb") as arquivo: resultado = pickle.load(arquivo) print(resultado["idade"])**

- O código gera um erro
- 25
- “idade”
- {‘nome’: ‘Ana’, ‘idade’: 25}

**5. Para acessar o valor de um nó filho em um documento XML usando xml.dom.minidom utilizamos o atributo __________.**

- .nodeContent
- .childNodes[0].nodeValue
- .textValue
- .getValue

**6. I. O módulo pickle pode armazenar objetos Python complexos, como listas e dicionários. II. Arquivos pickle podem ser abertos e editados manualmente em um editor de texto.**

- I – Falsa; II – Falsa
- I – Falsa; II – Verdadeira
- I – Verdadeira; II – Falsa
- I – Verdadeira; II – Verdadeira

---

← [Lendo e Escrevendo Arquivos XML](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a07-lendo-e-escrevendo-arquivos-xml.md) · [Finalização](../m04-encerramento/da34-m04-a01-finalizacao.md) →
