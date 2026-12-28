---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 6
titulo: "Estrutura dos arquivos iniciais"
duracao: "03:35"
status: transcrita
conteudo_id: 18407
video_id: "6b2a4292-3ad0-4a98-8de9-e7bed2007c95"
temas: []
---

# Estrutura dos arquivos iniciais

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Entendendo o Projeto Prático](../m06-rag/fc11-m06-a05-entendendo-o-projeto-pratico.md) · [Criando a base de documentos em Markdown](../m06-rag/fc11-m06-a07-criando-a-base-de-documentos-em-markdown.md) →

## Transcrição

**[00:00]** Bom, pessoal, o seguinte, tá? Esse vídeo aqui é apenas para a gente entender a base do projeto. Eu vou tentar fazer tudo da forma mais simples possível para que a gente não fique perdendo tempo com o código, mas entendendo principalmente os conceitos arquiteturais, tá? Então, somente para você saber, a gente está desenvolvendo essa aplicação com Python. O banco de dados, eu vou utilizar o Postgres. Com a extensão do PG Vector, tá? Então tem um Docker Compose. Então, se você tiver um Docker, você dá um Docker Compose up -d. A aplicação vai subir. Se você não estiver trabalhando com o Docker, o que eu recomendo é que você sempre trabalhe com o Docker, você pode instalar o Postgres localmente na sua máquina e fazer a instalação do PG Vector. Por isso que eu recomendo trabalhar com o Docker aqui nesse caso.

**[00:49]** Tem o meu .env.example, onde eu vou ter a URL de conexão com o banco de dados, o modelo de embedding que a gente vai utilizar da OpenAI, o chat model da OpenAI, a API key. Da OpenAI, que já está no meu .env, tá? O chat model, eu estou utilizando uma versão GPT-4.1 mini, é uma versão antiga, mas ela é bem rápida para a gente brincar e testar e etc. Então, independente do momento que você estiver vendo esse vídeo, somente para você saber, tá? Pontos importantes. Arquivo DB. Basicamente, eu tenho aqui três funções. Ou seja, uma para eu fazer a conexão com o banco, outra para eu testar a conexão. E essa aqui, na verdade, é a mais importante, que é para eu habilitar a inicialização, da utilização de vetor no banco de dados, para a gente poder fazer a busca semântica e etc.

**[01:43]** Então, é basicamente isso. A parte de config, você vai perceber que a gente vai trabalhar com o PyDantic. O PyDantic é uma forma de você estruturar suas classes no formato de... De dados, para que a gente consiga converter esses dados, trabalhar com esses dados, tipar essas informações e tudo mais. Então, eu estou criando aqui uma classe de settings, pegando essas informações que vêm das nossas variáveis de ambiente. E, finalmente, o nosso main aqui, o que ele está fazendo? Ele está... Simplesmente testando a conexão com o banco de dados e habilitando o PG Vector. Se você perceber, eu estou trabalhando com o Virtual Environment aqui do Python. É a forma mais tradicional de você trabalhar. Então, você pode olhar inclusive no README. Mas, se você ver, eu estou aqui.

**[02:31]** O meu terminal eu mostro aqui para mim. Para você ativar esse cara, você vai dar um source .venv. BIM, Activate, aí você ativa esse ambiente virtual. Para criar esse ambiente, você vai dar um Python, -m, deixa eu só pegar, Aqui, se dá um Python menos M, .vnv, e depois você dá um Activate para rodar. E para executar a aplicação, você vai dar um Python, app, main.py, E a aplicação vai rodar aqui na primeira vez. Isso aqui tem que estar funcionando.

**[03:20]** Então, é o que a gente fez aqui nesse primeiro vídeo, somente para a gente ter esse nosso primeiro commit e a estrutura aqui da nossa aplicação. Beleza? No próximo vídeo, a gente vai seguindo incrementalmente para ir criando a nossa aplicação.

---

← [Entendendo o Projeto Prático](../m06-rag/fc11-m06-a05-entendendo-o-projeto-pratico.md) · [Criando a base de documentos em Markdown](../m06-rag/fc11-m06-a07-criando-a-base-de-documentos-em-markdown.md) →
