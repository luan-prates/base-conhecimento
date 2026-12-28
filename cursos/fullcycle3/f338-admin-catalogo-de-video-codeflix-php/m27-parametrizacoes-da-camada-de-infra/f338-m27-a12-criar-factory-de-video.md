---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Parametrizações da camada de Infra"
aula: 12
titulo: "Criar factory de vídeo"
duracao: "05:34"
status: parcial
conteudo_id: 8829
video_id: "51df113d-da90-4d86-96ac-1cafc83f737e"
temas: []
---

# Criar factory de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Parametrizações da camada de Infra](f338-m27-parametrizacoes-da-camada-de-infra.md)

← [Criando teste unitário do model de vídeo](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a11-criando-teste-unitario-do-model-de-video.md) · [Interceptar a notification exception](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a13-interceptar-a-notification-exception.md) →

## Transcrição

> A legenda da plataforma termina em 03:21 de 05:34. O restante está pendente.

**[00:00]** Continuando o nosso processo de parametrização da nossa parte de vídeos aqui da infra, o que ainda falta fazer? A gente vai precisar disso em algum momento, que é justamente na parte de testes. Que é justamente criar nosso vector para conseguir criar alguns vídeos fakes aqui e fazer nosso teste de integração etc. Tanto o teste de integração quanto o teste de end-to-end também. Então deixa eu criar aqui o nosso faker para fazer isso. No nosso mesh, PHP, artisan, make, 2 pontos, vector. Vamos criar aqui o nosso vector de vídeo. Vídeo vector. E beleza. Link database, vectors. Temos agora o nosso vídeo vector. Não preciso associar nenhum model, porque automaticamente ele já pega o model vídeo e associa com esse cara aqui. Vou pegar de algum outro pra facilitar pra gente.

**[00:47]** E eu vou passar os valores. O ID já está lá no nosso fillable. Deixa eu importar esse str. Essa coisa consegue importar, não consegue. Beleza. Vamos passar o title. Description. E as demais informações, deixa eu pegar aqui o próprio arquivo de migration. Ver o que eu tenho que passar. Vou passar também o create-app. Normal. Essa aqui ela já vai colocar automaticamente. Mas como esse cara também já veio vindo da nossa entidade. Inclusive eu acho que lá no nosso... Aqui. Pois é.

**[01:32]** Vai ter que conferir. Nosso vídeo e unit test. Aqui no fillable eu vou colocar o create-app também. Porque eu vou colocar essa informação que vem já da nossa entidade. Roda esse teste aqui de novo, vai falhar. Falhou. Tem que falhar mesmo. Agora sabe o nosso vídeo. Vamos colocar o nosso create-app. Aqui de novo. Passou. Maravilha. Vamos colocar o nosso create-app. O que mais que a gente tem que colocar aqui do vídeo. Opened. Vou deixar como true.

**[02:18]** Eu podia fazer um range para deixar true ou falso. Mas aqui está ok para a gente. E se eu precisar de um dinâmico para mudar o true ou falso. Ou seja, eu precisar de um dinâmico diferente. Aí eu posso passar esse valor na hora de chamar o nosso vector. Waiting. Eu posso pegar aqui o nosso próprio... Enum. A gente tem um enum. Mais. O que eu tenho que passar aqui? Duração. O create-app já passei. Então, título, ID, título, description, nome de lançamento.

**[03:05]** Faltou este. A gente poderia também pegar aqui. Final. Add days. Por exemplo, adicionar. Por exemplo, 12 dias. Caso não 12 dias, mas anos. Add years. Ou subtrair. Não faz.

---

← [Criando teste unitário do model de vídeo](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a11-criando-teste-unitario-do-model-de-video.md) · [Interceptar a notification exception](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a13-interceptar-a-notification-exception.md) →
