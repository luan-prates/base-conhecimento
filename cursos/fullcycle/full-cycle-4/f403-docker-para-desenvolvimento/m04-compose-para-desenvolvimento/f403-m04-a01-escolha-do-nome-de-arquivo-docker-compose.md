---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 1
titulo: "Escolha do nome de arquivo Docker Compose"
duracao: "01:26"
status: transcrita
conteudo_id: 14685
video_id: "4ae546d8-ca58-43cb-baac-21911cf47fe9"
temas: []
---

# Escolha do nome de arquivo Docker Compose

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [Script de inicialização](../m03-dockerfile-para-desenvolvimento/f403-m03-a10-script-de-inicializacao.md) · [Build e context](../m04-compose-para-desenvolvimento/f403-m04-a02-build-e-context.md) →

## Transcrição revisada pela plataforma

Uma vez que temos múltiplos ambientes, podemos ter múltiplos arquivos de Docker Compose também. Uma boa prática é deixar esses arquivos na raiz ou em uma pasta separada e nomeá-los acrescentando um sufixo referente ao ambiente.

Exemplo: podemos ter um arquivo Docker Compose, dev.yaml para ambiente de desenvolvimento, um arquivo Docker Compose prod-yaml para ambiente de produção, um arquivo docker-compose-prod-yaml para produção, um arquivo docker-compose-staging para ambiente de staging, um arquivo docker-compose-homolog-yaml para ambiente de homologação, docker-compose-test-yaml para ambiente de testes.

Enfim, especificando o ambiente que você quiser montar, mas todo cuidado, porque ter múltiplos arquivos de Docker Compose pode fazer com que a sua aplicação fique difícil de manter, uma vez que as regras acabam ficando segregadas.

Na verdade, no Docker Compose temos mais recursos para reuso do código presente no YAML do que no Dockerfile. Podemos usar recursos como include, extends, para reutilizar o código. Veremos isso, inclusive, mais à frente, o que permitirá reaproveitar e organizar melhor as necessidades do projeto.

Então, vamos continuar nossa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** Salve, DAS, beleza? Uma vez que temos múltiplos ambientes, podemos ter múltiplos arquivos de Docker Compose também. Uma boa prática é deixar esses arquivos na raiz ou em uma pasta separada e nomeá-los acrescentando um sufixo referente ao ambiente. Exemplo. Podemos ter um arquivo Docker Compose, dev.yaml para ambiente de desenvolvimento, um arquivo Docker Compose prod-yaml para ambiente de desenvolvimento, um arquivo docker-compose-prod-yaml para produção, e um arquivo docker-compose-staging para ambiente de staging, um arquivo docker-compose-homolog-yaml para ambiente de homologação, docker-compose-test-yaml para ambiente de testes. Enfim, especificando o ambiente que você quiser montar, mas todo cuidado porque ter múltiplos arquivos de Docker Compose pode fazer com que a sua aplicação fique difícil de manter, porque as regras acabam ficando segregadas.

**[00:57]** Na verdade, no Docker Compose temos mais recursos para reuso do código que está dentro do YAML do que nós temos no Dockerfile. Podemos usar recursos como include, extends, para reutilizar o código. Veremos isso, inclusive, mais à frente. Isso vai permitir reaproveitar e organizar melhor as necessidades do projeto. Maravilha, pessoal. Então, vamos continuar nossa saga. É isso aí e até a próxima.

---

← [Script de inicialização](../m03-dockerfile-para-desenvolvimento/f403-m03-a10-script-de-inicializacao.md) · [Build e context](../m04-compose-para-desenvolvimento/f403-m04-a02-build-e-context.md) →
