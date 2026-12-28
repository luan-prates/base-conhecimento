---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Data loading e RAG"
aula: 4
titulo: "Carregamento de PDF"
duracao: "03:34"
status: transcrita
conteudo_id: 16549
video_id: "452d8b65-5112-4574-bb35-d82cc0fc9083"
temas: []
---

# Carregamento de PDF

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Data loading e RAG](fc18-m07-data-loading-e-rag.md)

← [Data loading com o WebBaseLoader](../m07-data-loading-e-rag/fc18-m07-a03-data-loading-com-o-webbaseloader.md) · [Iniciando com PgVector](../m07-data-loading-e-rag/fc18-m07-a05-iniciando-com-pgvector.md) →

## Transcrição

**[00:01]** Bom, pessoal, no vídeo anterior a gente conseguiu fazer esse cara rodar, mas a gente fez ele lendo o site do LangChain. A gente poderia ter colocado qualquer página. Agora, a gente vai fazer basicamente a mesma coisa que a gente fez, mas nós vamos fazer a leitura de um PDF. Então, eu peguei um PDF do site da OpenAI, que fala sobre o GPT-5. Estou colando o PDF aqui para a gente. Uma outra coisa que eu vou fazer, eu vou duplicar esse nosso documento, porque o carregamento acaba sendo muito simples. Então, eu vou colocar esse cara aqui, carregamento de pdf.py, quase que eu escrevo .php.

**[00:53]** E agora, então, eu tenho community document loader e aqui eu vou colocar o pypdf loader, tá? O pypdf é uma biblioteca do Python, tá? Então, já está no requirements.txt na hora que a gente instalou, tá? Então, é um... provavelmente o LinkedIn faz um wrap dessa biblioteca para conseguir trabalhar. e tem o recursive character text splitter. Então, nesse nosso caso aqui, o que eu vou fazer? Simplesmente, eu vou fazer o loader desse cara como pypdfloader Vou pegar aqui o meu GPT 5.pdf, vou dar um docs.loader e o restante basicamente acaba sendo a mesma coisa. Como esse pdf é gigante, eu não vou dar um print, eu vou fazer o seguinte, eu vou dar um print len de chunks, aí a gente consegue pelo menos saber quantos pedacinhos esse documento foi separado, fechou?

**[01:56]** Então, vamos lá. Python 5.2 aqui. Vou dar um Enter. E deu ruim aqui para mim, porque ele não conseguiu ler. Vamos ver o que deve ter acontecido aqui. Ele não conseguiu ler o caminho do arquivo. Deixa eu ver uma coisa. Deixa eu colocar um ponto barra aqui. Quem sabe pode ser alguma coisa desse tipo. Também não é, eu acho que vou ter que passar... Porque eu estou rodando ele fora da pasta dele, né? Deve ser isso, inclusive. Deixa eu colocar 5. Python 2, carregamento. Era isso aí, ó. Ele separou o documento em 350 chunks aqui pra gente, desses valores, tá? Então, um PDF foi separado em 350 pedacinhos. Então, dessa forma, galera, existem diversas bibliotecas que você pode trabalhar pra ler, mas dá pra perceber o quanto que o lang chain consegue abstrair. E perceba que quando ele faz isso, no final das contas, ele não traz apenas o pedaço do texto, ele traz metadados juntos. Então, se é um PDF, ele vai trazer metadados do PDF, sei lá, o autor do PDF, quando o PDF foi gerado e coisas desse tipo, tá? Então, eu acho que para carregamento de documentos já deu para vocês terem uma noção, mas a gente vai agora para uma parte, eu acho que mais legal, provavelmente, que é a parte de a ingestão de documentos de um banco de dados vetorial. Então, vamos nessa no próximo vídeo.

---

← [Data loading com o WebBaseLoader](../m07-data-loading-e-rag/fc18-m07-a03-data-loading-com-o-webbaseloader.md) · [Iniciando com PgVector](../m07-data-loading-e-rag/fc18-m07-a05-iniciando-com-pgvector.md) →
