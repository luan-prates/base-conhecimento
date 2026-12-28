---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "CI/CD configuration"
aula: 1
titulo: "Revisando o workflow de CI/CD"
duracao: "04:07"
status: transcrita
conteudo_id: 12809
video_id: "b04bd6f8-7edf-4575-9a69-3e83d49e044e"
temas: []
---

# Revisando o workflow de CI/CD

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [CI/CD configuration](f334-m24-ci-cd-configuration.md)

← [Testes de regressão do kafka listener de video parte 3 validação final](../m23-kafka-listener-do-cdc-de-video/f334-m23-a04-testes-de-regressao-do-kafka-listener-de-video.md) · [Criando um repositório do dockerhub e secrets no github actions](../m24-ci-cd-configuration/f334-m24-a02-criando-um-repositorio-do-dockerhub-e-secrets-no.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem vindos a mais uma aula. E bom, chegou a hora de a gente revisar uma palavra que estava me encomendando muito, que é o CICD. Porque como a gente fez o copy paste do último repositório que era o Admin, as configurações do CICD vieram e a gente até tinha ajeitado algumas coisas, mas claro que elas ficaram quebrando por muito tempo porque a gente ainda não tinha voltado pra ver então agora chegou a hora vamos deixar redondinho no nosso se acha de é publicando na imagem gerada na aplicação jarzinho dockerfile lá no nosso querido é registro e depois a gente vai baixar aqui e ver nossa aplicação executando né ao invés de executar via intelij então bora lá vamos revisitar aqui ó o primeiro o action de CI então ele está nas branches feature e bug fix beleza a gente habilita aqui o manual então fica pra gente executar e o que ele faz basicamente é baixar aqui o manual, então fica para a gente executar e o que ele faz basicamente é baixar aqui o nosso código fonte, configura para jdk17 e roda um Gradle Test, então o CI é bem simples. O CI-CD ele está rodando nesses vários branches aqui, inclusive está com o feature bugfix, mas o bugfix eu estava usando outro nome de branch, estava usando um branch chamado sessions e por isso que ele nem estava buildando. Eu vou até colocar essa minha branch aqui,

**[01:41]** não vou deixar não, vou deixar assim mesmo e depois a gente habilita normalmente para executar e o site está na man na master é redundante não tem que ver qualquer tal seu repositório e utilizar o grupo aqui é de lope hotfix release e módulos já deixado módulo aqui porque eu estava usando módulos antes e depois eu mudei para sessões vamos lá, env a gente está declarando aqui uma uma variável de ambiente apontando para o lugar o qual é o recurso no registry, só que esse cara ainda nem existe, a gente vai criar e aí o que a gente faz basicamente, vamos lá, testes e o build.

**[02:28]** Então a gente roda esses dois jobs. Então o primeiro deles é basicamente o que tem lá em CI, então é rodar os testes. O segundo, que é o build e deploy para o registro. Então a gente baixa o código fonte, configura a JDK, valida a versão do wrapper, que é o Gradle, faz o build da aplicação com clean, a gente seta qual é a build tag, ou seja, qual é a versão dessa nossa aplicação que a gente pega com base na branching e pega só o sufixo dele ou melhor, pega o branching inteiro, mas mudando o barra para a underline e pega qual é o build number, e aí concatena os dois e coloca essa variável de ambiente dentro das environments para a gente poder acessar aqui embaixo.

**[03:26]** Aqui é só um print do que a gente definiu, depois a gente vai fazer o login no docker hub e vai fazer o push dessa nossa imagem. Vamos ver como é que é o dockerfile. Esse é o dockerfile final de execução, então a gente basicamente depois que executa a aplicação e é gerado o binário que fica aqui na raiz, a gente passa o arquivo jar pra dentro faz uma configuração de user e depois o comando pra executar é esse então tá bom, o que a gente vai fazer basicamente é criar esses caras no nosso registry e ver funcionar, então a gente vai fazer isso já na próxima aula

---

← [Testes de regressão do kafka listener de video parte 3 validação final](../m23-kafka-listener-do-cdc-de-video/f334-m23-a04-testes-de-regressao-do-kafka-listener-de-video.md) · [Criando um repositório do dockerhub e secrets no github actions](../m24-ci-cd-configuration/f334-m24-a02-criando-um-repositorio-do-dockerhub-e-secrets-no.md) →
