---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Parametrizações da camada de Infra"
aula: 10
titulo: "Criando os relacionamentos entre as tabelas nos models"
duracao: "05:29"
status: transcrita
conteudo_id: 8827
video_id: "06476f5e-3812-4d71-ad54-86b6210bc5c5"
temas: []
---

# Criando os relacionamentos entre as tabelas nos models

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Parametrizações da camada de Infra](f338-m27-parametrizacoes-da-camada-de-infra.md)

← [Criando as tabelas de relacionamentos entre vídeos categorias genres e castmembers](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a09-criando-as-tabelas-de-relacionamentos-entre.md) · [Criando teste unitário do model de vídeo](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a11-criando-teste-unitario-do-model-de-video.md) →

## Transcrição

**[00:00]** Agora que nossas tabelas já estão criadas, o que nós podemos fazer agora? O que é interessante fazer e importante é criar justamente os relacionamentos. Então pra isso a gente pode vir aqui nos nossos modelos e vamos começar pelo nosso modelo de vídeo. Vamos criar aqui um relacionamento 1 por 1. Vamos criar um relacionamento permanente com categorias, relacionamento menos de um menos de um menos. E aqui vamos retornar. Olha que legal. Já completou pra mim. Relacionamento de um menos com um modelo categórico. O mesmo agora para gêneros. Retornar no modelo gênero.

**[00:50]** E também castmembers. Retornar no nosso modelo castmembers. Só pra desencargo de consciência já vou passar o nome da tabela que faz o pivô. É justamente a castmembers video. Deixa eu ver se é esse nome mesmo. Aqui. Base. Relations. Castmembers video. E quais as outras relações que a gente precisa também ter. Agora o relacionamento de um para um. Pra retornar a mídia do vídeo. Só que a mídia aqui tem uns pontos bem importantes. Deixa eu fazer aqui.

**[01:36]** Public function. Pra retornar aqui no caso eu preciso do vídeo. Vou chamar até de mídia. Um eu vou chamar de mídia e outro eu vou chamar de estrela. Não fica estranho depois. Vou arrancar aqui o relacionamento. Catch one. De um para um. Onde eu pego aqui o nosso próprio mídia. Perfeito. Ok. Vou trapelo o tipo. Vou fazer um where. Type. Se eu trapelo com o meu type. Seja igual a vídeo. Esse vídeo aqui. O tipo a gente colocou justamente as keys do nosso enum. A gente tem um enum.

**[02:22]** Chamado. MediaTypes. Aqui no caso é um MediaType vídeo. E aqui eu pego. O verb. E pego a key dele. Perfeito. Vou repetir essa mesma lógica aqui. Para trazer. No caso agora. O trailer. Tá certo. Eu só passo o type e o salmudo para. Trailer. Ok. E vou trazer também. As nossas imagens. Aqui.

**[03:08]** Image. Até que me ouviu falar. É um relacionamento. De um para um. Aqui eu pego o nosso. Image. Vídeo. Aqui eu passo o nosso. Image. Type. O tipo que eu vou pegar aqui. Vai ser, no caso, por exemplo. Vai ser pelo Banner. Logo esse relacionamento aqui eu vou chamar de Banner. Para deixar bem claro. Agora eu duplico isso aqui para os outros também. Temos o Banner. Temos a Thumb. Aqui eu salmudo para Thumb.

**[03:56]** E o último. Para a ThumbHalf. ThumbHalf. Aqui eu salmudo o Filter para ThumbHalf. Perfeito. Relacionamentos criados no nosso modelo de vídeo. A gente pode fazer o relacionamento inverso também. Por exemplo, as vezes você está na mídia de vídeo. E quer saber qual é o vídeo dessa mídia. Aí você pode fazer o relacionamento ao contrário. Vou retornar no vídeo. Retorne. Isso. Perfeito. Eu faço aqui. Fica no Image também.

**[04:42]** Mas eu estou com a imagem e eu quero saber qual é o vídeo que ela faz referência. Aí você pode vir também no seu Genre. E fazer o relacionamento de menos em menos com os vídeos. Com vídeos. Perfeito. Faço em categoria a mesma coisa. Aí eu também poderia criar um Trait. Para ter esses relacionamentos comuns. Ok. Então a gente criou agora todos os relacionamentos. Então é isso aí. Bora para a próxima aula.

---

← [Criando as tabelas de relacionamentos entre vídeos categorias genres e castmembers](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a09-criando-as-tabelas-de-relacionamentos-entre.md) · [Criando teste unitário do model de vídeo](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a11-criando-teste-unitario-do-model-de-video.md) →
