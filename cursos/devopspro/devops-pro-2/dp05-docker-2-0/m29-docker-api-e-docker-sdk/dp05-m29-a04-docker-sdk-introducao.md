---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker API e Docker SDK"
aula: 4
titulo: "Docker SDK - Introdução"
duracao: "06:04"
status: transcrita
conteudo_id: 614
video_id: "3b862566-3c87-4ec4-8a6d-48088454d814"
temas: []
---

# Docker SDK - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker API e Docker SDK](dp05-m29-docker-api-e-docker-sdk.md)

← [Docker API - Operações Básicas](../m29-docker-api-e-docker-sdk/dp05-m29-a03-docker-api-operacoes-basicas.md) · [Docker SDK - Python](../m29-docker-api-e-docker-sdk/dp05-m29-a05-docker-sdk-python.md) →

## Conteúdo

Documentação do Docker SDK:
 https://docs.docker.com/engine/api/sdk/

## Transcrição

**[00:00]** Bom, você viu que utilizar a API REST para executar as instruções no Docker Demon, no Docker G, funciona, é legal, mas, cara, são muitas operações ali, fazer a chamada via CURL ou diretamente via HTTP, não é nada prático. E é por isso que eu quero agora falar com você sobre o SDK do Docker, o Software Development Kit, que são as bibliotecas que você utiliza a sua linguagem é usual, a sua linguagem favorita para interagir com o Docker também. É claro, debaixo dos panos ali, ele vai estar utilizando essas APIs REST, mas cara, facilita bastante porque você está programando, você consegue colocar lógica de programação e não precisa utilizando essas APIs REST, mas cara facilita bastante porque você tá programando, você consegue colocar lógica de programação e não precisa implementar do zero as chamadas de API, você poderia fazer? Poderia, mas utilizar o SDK vai te ajudar bastante porque você tem aí a comunidade já mexendo nessas bibliotecas, são projetos Open Source, algumas linguagens têm ali a manutenção, a criação da própria doc, são bibliotecas suportadas pela própria doc e outras pela comunidade.

**[01:12]** Mas as que eu já utilizei, cara, funcionam muito bem e é claro que cada uma vai ter ali a sua característica. Para você achar qual é SDK para a sua linguagem e tudo mais, você tem isso na documentação da Docker, lá na página da Docker. Eu vou te mostrar aqui agora, deixa eu abrir aqui, certo? Deixa eu compartilhar aqui. Aqui, nesse link que eu vou colocar aí embaixo na plataforma, você tem mais detalhes sobre toda a parte de uso de SDK com o docker engine você tem aqui as duas linguagens que são suportadas direto pela docker né que tem bibliotecas já suportadas pela docker de forma oficial que é go e python que faz todo sentido, porque se você não sabe, o Docker foi escrito em Go, então faz todo sentido já ter ali uma biblioteca feita em Go.

**[02:13]** E Python, como você deve ver aí no mercado, é uma linguagem amplamente utilizada, principalmente para criar scripts, trabalhar com DevOps, as principais automações são escritas normalmente em Python, você pode escrever em outras linguagens, mas o padrão de mercado é o Python, então faz todo sentido, né? Go e Python ser suportado ali pela própria Docker. Então, aqui na documentação, ele vai cobrir mais a parte de uso com o Go, o Python e chamada HTTP via CRO que a gente já fez aqui. Mas, cara, se você olhar aqui embaixo, eu tenho também bibliotecas, como eu disse, não são oficiais, não são mantidas ali pela equipe da Docker doc mas é mantido pela comunidade e funciona muito bem por exemplo tem aqui é de ser chato e que eu já utilizei certo é funciona muito legal funciona muito bem tem é bem documentado que você consegue ver como funciona você consegue é investigando um pouco mais a pn também é o sdk você consegue entender como ele funciona e a API também, o SDK, você consegue entender como ele funciona aí a mecânica e fica muito claro você utilizar, é importante também você ter aqui a documentação da API REST para te ajudar porque normalmente é um depar, tem um wrapper, tem um encapsulamento para cada API então ajuda você entender mais eu tenho aqui para ser mais mais que hoje eu já utilizei como eu disse esse de C Sharp qual outro que eu utilizei também esse aqui ó de Node. época Achei mais complexo do que o Docker Node

**[04:08]** Você consegue utilizar também se você quiser Mas em Node eu sugiro mais aqui o Docker Node Você vê que é bem fácil de entender aqui pela documentação Como trabalhar com ele Tem aqui também, qual foi o outro que eu utilizei? Ah, e depois eu utilizei o de Python, que é o oficial, e o Ingo. O Python, especificamente, que é o que eu vou mostrar mais aqui no exemplo, ele, cara, é muito simples, a documentação é bem interessante. Deixa eu colocar aqui interessante deixa eu colocar aqui entrar aqui em cima aqui embaixo a documentação é do sdk do python é muito bem feita não você tem aqui é bem discriminado bem detalhado aqui cada é chamada cada método disponível para você trabalhar os retornos os parâmetros eu gosto muito da documentação o digo eu utilizei pouco não pode falar a verdade é mas também é bem legal ele é mais complexo tá o digo ele tem mais passos ali de execução encapsula menos as funcionalidades mas também é a recomendo que você utilize é é bem legal.

**[05:26]** Então, se você quer criar aplicações que vão interagir ali com o Docker, eu recomendo que você utilize o SDK. É importante você conhecer a API REST, mas sem dúvida, se você quer começar a desenvolver interagindo com o Docker, começa pelo SDK e utiliza a API só como referência, certo? Então, agora, no próximo vídeo, eu vou te mostrar algumas operações, como montar o ambiente aqui com Python e fazer aqui algumas manipulações com o Docker interagindo lá, criando containers e trabalhando via linguagem de programação e não com linha de comando.

---

← [Docker API - Operações Básicas](../m29-docker-api-e-docker-sdk/dp05-m29-a03-docker-api-operacoes-basicas.md) · [Docker SDK - Python](../m29-docker-api-e-docker-sdk/dp05-m29-a05-docker-sdk-python.md) →
