---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Data loading e RAG"
aula: 3
titulo: "Data loading com o WebBaseLoader"
duracao: "06:06"
status: transcrita
conteudo_id: 16548
video_id: "22b2efc0-c585-4284-8158-1a7dcdf1f7cb"
temas: []
---

# Data loading com o WebBaseLoader

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Data loading e RAG](fc18-m07-data-loading-e-rag.md)

← [Chunking](../m07-data-loading-e-rag/fc18-m07-a02-chunking.md) · [Carregamento de PDF](../m07-data-loading-e-rag/fc18-m07-a04-carregamento-de-pdf.md) →

## Transcrição

**[00:01]** Bom, pessoal, agora a gente vai iniciar essa ideia de fazer carregamento de documentos e depois busca semântica e todos esses tipos de coisa nesse capítulo, mas a gente vai começar com algo bem simples, que é utilizar o Web Base Loader para você conseguir fazer carregamentos de sites. Agora, uma coisa importante aqui para vocês. O LangChain tem esse recurso para... pegar essas informações de um determinado site, tá? Por outro lado, existem outras ferramentas, outras bibliotecas, até serviços pagos, sei lá, FireCrawl, por exemplo, que ele consegue fazer realmente um webcrawling recursivo, navegar por muitos dados e tudo mais, tá? Então, nesse nosso caso aqui, a gente vai utilizar aqui o WebBaseLoader, que a gente já tem aqui no LangChain, mas vai servir bem de exemplo, pelo menos para você entender que Isso é possível e a gente, muitas vezes, fazendo um sistema mais simples, isso aqui já é o suficiente para a gente. Então, o que eu vou fazer? Eu vou dar um from lang chain, community, aqui para mim, ponto document loaders, docu... Está difícil, hein? Document loaders, import web-based loader.

**[01:27]** Basicamente é isso, community.documentloader. Será que eu estou escrevendo alguma coisa errada? Porque ele não está achando, cara. Deixa eu ver esse cara aqui, espera aí. Acho que eu devo ter colocado alguma coisa errada aqui. Bom, vou deixar aqui, se ele não conseguir a gente dá um pip install, se ele não tiver. Aí eu vou dar um lang chain aqui para mim. E adivinha qual eu vou utilizar agora? TextSplitters, usando o Recursive Character TextSplitter aqui para mim também. Isso aqui, para mim, vai ser importante. Por quê? Porque o Recursive Character TextSplitter vai permitir que eu separe e faça o chunking dos meus documentos. É aquilo bem que a gente falou no início. Então, eu vou colocar o seguinte. Olha só que interessante. Loader é igual a WebBaseLoader.

**[02:21]** Aqui, basicamente, de uma forma bem simples, eu vou colocar https://www.langchain.com. Coloquei assim. E agora, para eu fazer o carregamento, eu dou um docs igual a loader.load. Apenas isso, galera. E com isso, eu já estou feliz, carreguei essas informações. Agora, o que eu vou fazer para me ajudar? Eu vou rodar um splitter. Então, eu vou colocar um Splitter, Recursive Character Text Splitter, vou colocar aqui o Chunk Size de 1000 e um Overlap de 200, eu vou diminuir até aqui para a gente ter mais documentos e para a gente ver o Overlap de uma forma mais simples aqui também para a gente. Então, eu fiz a minha separação e agora eu vou fazer o seguinte, chunks é igual a Splitter, Split Document, e agora eu posso fazer um For Chunk in Chunks, Page... Posso colocar, não preciso colocar Page Content, vou colocar apenas o chunk inteiro aqui pra gente ver e ver se resolve a nossa vida. Eu tô achando que a gente vai ter que importar esse documento aqui, essa dependência, tá? Vamos ver o que vai rolar. Python, cinco loaders, aqui pra mim. É isso mesmo, ele tá precisando de um módulo aqui pra gente e vamos botar esse cara aqui.

**[03:46]** Provavelmente deve ser o LangChain Community, tá? Então, eu vou usar uma manha aqui com o cursor, tá? Mas é somente para facilitar a vida. Eu vou colocar aqui, ó. Instale via pip o LangChain Community. dê um freeze e armazene no requirements.txt. Então, ele vai instalar, aí ele vai pegar todos os pacotes que estão sendo utilizados e instalando e atualizar meu requirements.txt. Vamos ver se ele gera o meu comando aqui para mim. Então, ele gerou, pip install aqui para mim. Então, deixa eu dar um enter, vamos ver se vai rolar. Aqui, falou que eu até posso fazer um update available. Vamos rodar agora novamente para ver se vai funcionar, galera. Rodando...

**[04:44]** Aí, show! Então, agora a gente teve, de fato, uma busca e a gente teve um resultado aqui pra gente. Então, vamos ver como é que funciona toda essa parada. Na realidade, é conteúdo pra caramba. Então, perceba que ele leu o site do LangChain e separou em diversos pedaços. Então, cada pedaço desse, a gente está explitando esse cara aqui. Percebe? Cada parte desse é um documento explitado, ou seja, foi pego no site do LangChain, e se a gente fosse colocar num banco de dados aqui, era basicamente isso que iria acontecer, tá vendo? Então, ele já consegue trazer o título da página, a descrição da página, a língua, então, todos esses dados a mais que ele está trazendo aqui, metadata, e o source, title, tudo isso, o web baseloader consegue trazer, carregar para a gente, faz o splitter, e a gente fica com esses dados de metadata que vão nos ajudar, por exemplo, se a gente for enfiar esses dados dentro de um banco de dados vetorial, por exemplo. Então, isso aqui é bem comum e está feita, então, uma leitura lá do site do LangChain do que a gente precisava.

**[05:57]** Fechou? No próximo vídeo eu vou mostrar a gente fazendo mais ou menos a mesma coisa através de um documento PDF. Vamos nessa!

---

← [Chunking](../m07-data-loading-e-rag/fc18-m07-a02-chunking.md) · [Carregamento de PDF](../m07-data-loading-e-rag/fc18-m07-a04-carregamento-de-pdf.md) →
