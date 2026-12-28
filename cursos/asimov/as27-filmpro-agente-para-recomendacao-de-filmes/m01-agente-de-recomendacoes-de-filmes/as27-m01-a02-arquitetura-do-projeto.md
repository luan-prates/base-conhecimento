---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "FilmPro - Agente para Recomendação de Filmes (projeto)"
modulo: "Agente de recomendações de filmes"
aula: 2
titulo: "Arquitetura do Projeto"
duracao: "05:03"
status: transcrita
conteudo_id: 72915
video_id: "1c76e14c-5324-4686-9e60-ade64de023d6"
temas: []
---

# Arquitetura do Projeto

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [FilmPro - Agente para Recomendação de Filmes (projeto)](../as27-filmpro-agente-para-recomendacao-de-filmes.md) › [Agente de recomendações de filmes](as27-m01-agente-de-recomendacoes-de-filmes.md)

← [Introdução](../m01-agente-de-recomendacoes-de-filmes/as27-m01-a01-introducao.md) · [Versão Básica do FilmPro](../m01-agente-de-recomendacoes-de-filmes/as27-m01-a03-versao-basica-do-filmpro.md) →

Material: <https://drive.google.com/file/d/1BtzwWYTMQEm_FP7r_NwoxgugFOckcJU-/view?usp=drive_link>

## Transcrição

**[00:00]** Olá, muito bem-vindos a nossa aula novamente. E nessa aula eu vou te mostrar como é que é a arquitetura do filme PRO. Então, você está vendo aí na tela um diagrama que tem a arquitetura básica do filme PRO. Então, o filme PRO é dividido basicamente em interface gráfica, um back-end e dentro do back-end ele faz chamadas ao Agno, que faz chamadas à inteligência artificial da OpenAI. Então, o fluxo ocorre da seguinte forma, você vai ter um usuário aqui no número 1, ele vai fazer uma requisição na página, que é a página de entrada do filme PRO. Você vai ter uma caixinha de busca e ele vai entrar com algum termo de busca, tipo sci-fi anos 80, então filme parecido com o filme do Diana Jones e por aí vai.

**[00:45]** Essa interface gráfica é composta de HTML, CSS e tem um pouquinho de Javascript. Então, ela vai fazer uma chamada, JSON, para o endpoint recommendations, que é o endpoint que tem uma função associada no FastAPI. Lembrando que quem é o servidor mesmo, não é o FastAPI, é o vCore. Mas assim, como o vCore é bem transparente, a gente não lida com ele diretamente, na maioria dos casos, então a gente está mais preocupado com o que acontece depois dele, dentro do back-end. O que acontece depois dele é o FastAPI, que é a parte mais interessante. Então o FastAPI vai ter lá uma função que vai ser executada e vai passar esse pedido de recomendação do filme para o agente Agno, tá? Então ele vai fazer uma instanciação do agente Agno e aí vai passar essa solicitação.

**[01:34]** Aí o Agno vai utilizar a inteligência artificial do OpenAI. A inteligência artificial é a que vai usar o poder cognitivo dela para orquestrar a busca. Ela vai utilizar ferramentas internamente, ela tem uma ferramenta de busca web. Eu estou utilizando aqui o motor de busca do DuckDuckGo, mas poderia ser o Google também. Ou poderia ser mais de um, você pode adicionar mais de um para ter mais resultados. E o prompt é enviado para a IA pelo Agno, o prompt mais um esquema de resposta. Por quê? Porque eu quero aproveitar no FastAPI a resposta da IA. Se for texto puro a resposta, não adianta para mim, porque o Python não tem poder cognitivo de entender o texto. Mas se o OpenAI, que tem esse poder cognitivo, conseguir estruturar a resposta num JSON e esse JSON dentro do Agno for validado e transformado em um objeto Pydentic, que é um objeto Python.

**[02:29]** O back-end tem condições de retornar esse objeto na forma de JSON para o front-end. E aí vai aparecer para o usuário aquela lista de filmes que são as recomendações. É claro que o orquestrador da busca é o OpenAI, é a Inteligência Artificial. A Inteligência Artificial, além de usar a ferramenta de busca, ela vai usar uma ferramenta que a gente vai desenvolver também. Porque a ferramenta de busca como DuckDuckGo, Google, Bind, eles são ferramentas de busca geral. Não são ferramentas de busca de filme. Então eu estou utilizando um API para isso, para essa ferramenta que a gente vai criar. Essa é uma API gratuita, o OMDB. Tem a IMDB, mas ela é paga, se não me engano, e é a mais conhecida.

**[03:15]** Mas o que eu queria dessa OMDB eram alguns fatos sobre o filme, como por exemplo a nota do IMDB que ele tem aqui. Pôsteres, atores, ou seja, confirmar algumas coisas que numa busca geral pela internet pode ser que não esteja batendo esses dados. E aqui a Inteligência Artificial vai poder utilizar uma ferramenta providenciada pelo Agno, ferramenta que a gente escreve e providencia através do Agno, para fazer busca nessa API. Aí isso vai fazer com que os resultados sejam muito mais assertivos, assim tenha muito menos erros. Então ao longo do projeto a gente vai começar com uma parte mais simples, que é a conversa do agente com a ferramenta de busca, DuckDuckGo. E depois a gente vai estruturando ele para que ele tenha suas próprias ferramentas, que é a ferramenta de busca no OMDB, até passar pela API e finalmente ter a interface gráfica.

**[04:11]** A gente vai fazendo a coisa por estádios. E eu vou te mostrar esses estádios, não necessariamente um versionamento como Git, mas em diretórios com versões diferentes, porque eu quero que você tenha a capacidade de comparar, mesmo sem saber usar o Git. Então vai ficar filme pro V1, filme pro V2, até a gente chegar à versão final. Então você tem uma ideia da arquitetura, não uma arquitetura complexa, só que é uma arquitetura assíncrona, porque o FastAPI é assíncrono e o cliente Agno, que é um cliente de IA, ele também é assíncrono, ele tem a capacidade de ser assíncrono. Na próxima aula a gente vai começar a fazer a implementação desse projeto. Lembre-se que ele vai começar com uma coisa bem simples e depois a gente vai deixando ele mais aperfeiçoado. A gente vai melhorando, melhorando, até chegar na parte da API e depois a interface gráfica.

**[04:59]** Tá bom? Então a gente fica aí. Até a próxima aula. Tchau, tchau.

---

← [Introdução](../m01-agente-de-recomendacoes-de-filmes/as27-m01-a01-introducao.md) · [Versão Básica do FilmPro](../m01-agente-de-recomendacoes-de-filmes/as27-m01-a03-versao-basica-do-filmpro.md) →
