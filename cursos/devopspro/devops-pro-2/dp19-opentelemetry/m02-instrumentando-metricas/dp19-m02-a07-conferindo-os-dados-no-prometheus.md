---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "Instrumentando Métricas"
aula: 7
titulo: "Conferindo os dados no Prometheus"
duracao: "09:11"
status: transcrita
conteudo_id: 1236
video_id: "cbcd84c0-f674-40ad-8de8-2c97a6d0b675"
temas: []
---

# Conferindo os dados no Prometheus

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [Instrumentando Métricas](dp19-m02-instrumentando-metricas.md)

← [Adicionando métricas Histogram](../m02-instrumentando-metricas/dp19-m02-a06-adicionando-metricas-histogram.md) · [Introdução](../m03-instrumentando-trace/dp19-m03-a01-introducao.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Bom, galera, então para a gente encerrar aqui esse capítulo, vamos dar uma incrementada aqui, não só instrumentar, mas vamos visualizar também as informações, vamos ver esse cara funcionando aqui integrado com o Prometheus. Um ponto importante aqui, eu vou mostrar aqui como utilizar o Prometheus, como trabalhar com o Prometheus de uma maneira simples e rápida. Não é um setup de produção. A gente vai rodar aqui em containers docker. Eu vou pegar um setup aqui pronto. Depois eu vou disponibilizar aí para você. Vai estar aí embaixo na plataforma, junto com o código do projeto já instrumentado. Então não utiliza esse cara para produção. É simplesmente aqui didático. Se você quiser saber mais sobre o Prometheus, tem nosso curso de Prometheus, módulo de Prometheus, que você pode e deve acessar lá, montar o seu Prometheus no Kubernetes e botar ele para rodar com a sua aplicação aqui instrumentada.

**[01:05]** Então, aqui é só para a gente ver. É uma questão muito mais didática realmente. Fechou? Então, vamos lá. Eu vou compartilhar aqui a minha tela. E aí, agora, para a gente botar esse cara para rodar no Prometheus, eu vou fazer o seguinte. Primeiro, eu vou matar aqui o processo. E aqui, eu vou vir agora, tá? Vira aqui no meu projeto, certo? E aqui, esse meu projeto, ele já tem aqui, ó, um Docker Compose com as aplicações, né? Na verdade, é a mesma aplicação, como eu disse, né? Conectadas aqui, né, em rede. E uma vai chamando a outra, né? Uma instância vai chamando a outra. Então, você vê aqui, o app A, ele chama o app B, que chama... Aqui, no caso, ele não chama o app B, o app C, mas poderia chamar aqui o app C e por aí vai. Então, a gente vai ter essa estrutura que eu tinha mostrado aqui para vocês. Que eu tenho aqui o app A, chamando aqui o app B, certo?

**[02:12]** Aqui, e aí, no caso, eu não botei lá o app C, mas depois a gente vai fazer isso, a gente vai fazer isso futuramente. O que a gente vai fazer aqui agora, com o Metric, só esse aqui já vai atender de boa, certo? Então, vamos rodar esse cara aqui no Docker. O primeiro passo que eu vou fazer vai ser atualizar esse requirements aqui, porque eu importei bibliotecas, eu coloquei aqui mais algumas coisas. Eu vou atualizar esse cara com o ambiente que a gente tem aqui agora. Então, eu vou ver aqui, pip freeze, certo? E aí, ele vai mostrar aqui. Aqui, eu tenho o pip freeze, certo? E aí, eu vou botar o requirements para atualizar aqui, beleza? E aí, a gente vai ver aqui, deixa eu ver aqui no requirements. Agora, eu vou mostrar aqui, só para você ver, ele atualiza aqui as bibliotecas, certo?

**[03:08]** Isso aqui para o Docker é importante, ok? Depois disso, o que eu vou fazer? Depois de atualizar aqui o Requirements, eu vou colocar a configuração do Prometheus. De novo, o foco aqui não é ensinar Prometheus, então aqui eu já tenho aqui, né, Prometheus. De novo, o foco aqui não é ensinar Prometheus. Então, aqui eu já tenho aqui, né, Prometheus. E aí eu tenho aqui o meu arquivo prometheus.emo que vai ser o meu arquivo de configuração. Vai estar aqui. E aí aqui eu tenho já as configurações para a coleta das métricas, para os scraps, certo? E aqui eu já tenho o Prometheus que eu vou adicionar no meu Compose.

**[03:53]** De novo, cara, isso aí vai estar disponível para vocês. É só conferir aí embaixo na plataforma, certo? Então, legal. Já está aqui. Agora eu vou fazer o seguinte, eu vou fechar aqui, beleza? E agora, eu vou subir aqui a minha aplicação. Eu só vou fazer o seguinte, eu já vou deixar aqui configurado, aqui já tem o URL, e eu já vou botar aqui ó uma latência zinha né pelo menos na aplicação a a gente vê aqui um atraso para a gente ver a mudança lá das métricas então aqui eu vou voltar aqui agora no meu terminal e agora eu executo deixa eu subir aqui diretó aqui ó, compose, vou executar o comando docker compose up menos d, e aqui eu vou executar o build para ele construir, aí eu tenho que ter o docker rodando aqui na minha máquina, deixa eu rodar aqui o docker não tem problema vamos lá, tá aqui agora o docker desktop tá subindo aqui, né, beleza já até subiu e agora vamos ver esse cara do que eu compouso e up menos de Deus ele vai aqui baixar a imagem do prometeu vai fazer todo o processo de build de novo não vou entrar em detalhe aqui de doc tem o curso de doc tem o curso de Prometheus. Aqui o objetivo é a gente ver realmente rodando.

**[05:27]** Então aqui, ó. Ele vai rodar. Beleza. Ramp, install. Ok. Vamos lá. Ok. Está fazendo aqui a construção de tudo. E aí, beleza. Vamos ver aqui o que aconteceu. Vamos lá. Ah, deixa eu ver aqui que eu acho que eu fiz besteira. Deixa eu ver aqui. É, o que eu fiz? Eu botei aqui o diretório e aqui eu botei ele mapeado direto no caminho errado. Não tem problema. Acerta aqui. Faz certo, dá certo. Isso aí já vai estar disponível para vocês. Deixa eu subir. Ah lá, beleza. Então agora, aqui eu já tenho rodando. Vamos lá.

**[06:13]** Localhost 8080. Aqui a minha aplicação. Se eu botar aqui, 8080 não, 8000. Se eu colocar aqui, sei lá, 8001. Eu vou ter aqui a minha aplicação B. Se eu duplicar aqui, 8.001, está lá, o B está funcionando. E aí, se eu vir aqui em localhost 9090, eu vou ter o meu Prometheus lindo e maravilhoso. Certo? E aí, agora, eu posso pegar aqui as métricas e eu posso consultar. Vou vir aqui agora. Vamos ver. Olha lá. As minhas métricas já estão disponíveis aqui no Prometheus.

**[07:02]** Se eu pegar aqui agora, simular aqui uma requisição, ele vai no A, vai no B, na aplicação A, chama a aplicação B, retorna a informação, e aí eu tenho aqui as minhas métricas. Então, o que a gente fez aqui nesse capítulo? Nós conseguimos instrumentar a nossa aplicação, adicionar aqui as métricas com todos os tipos possíveis de métricas do OpenTelemetry e você viu rodando aqui na prática com o prometeus integrado bonitinho que a gente está utilizando ali o Xporter do prometeus subimos o prometeus e vimos aqui ele rodando na prática aqui, coletando a instância correta, coletando aqui as métricas da mesma forma você vê aqui, a aplicação A ela está aqui com um delay, né então, cara, tudo aqui funcionou corretamente aqui em nível de métrica eu posso chamar aqui novamente, chamar aqui mais algumas vezes, e aí a gente consegue pegar aqui e ver as métricas. Se eu quiser ver aqui uma outra métrica, sei lá, pegar aqui aquele total, o request total, eu consigo ver aqui também, certo?

**[08:22]** Então, cara, a gente conseguiu fazer aqui a coleta, fazer aqui a, certo? Então, cara, a gente conseguiu fazer aqui a coleta, fazer aqui a, ou melhor, fazer a instrumentação, fazer aqui a coleta do Prometheus, agora você tem total capacidade de instrumentar as suas aplicações, expor as métricas e, se você fizer o módulo de Prometheus, também subir o Prometheus consultar tudo montar dashboards irados pra você saber exatamente o que está acontecendo com a sua aplicação em relação a médicos certo então a gente encerra o capítulo vai ter aí é embaixo a o código todo completinho comprometeu tudo certo pra você conferir e vamos agora para o próximo capítulo, onde a gente vai falar sobre Tracing, fechou? Então, bora lá.

---

← [Adicionando métricas Histogram](../m02-instrumentando-metricas/dp19-m02-a06-adicionando-metricas-histogram.md) · [Introdução](../m03-instrumentando-trace/dp19-m03-a01-introducao.md) →
