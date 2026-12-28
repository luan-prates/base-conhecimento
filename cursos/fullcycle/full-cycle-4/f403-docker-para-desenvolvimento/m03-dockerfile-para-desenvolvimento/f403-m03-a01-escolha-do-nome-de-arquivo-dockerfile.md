---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Dockerfile para desenvolvimento"
aula: 1
titulo: "Escolha do nome de arquivo Dockerfile"
duracao: "01:58"
status: transcrita
conteudo_id: 14673
video_id: "642d8f0e-493d-4fa7-aeb1-1ef276f3dd29"
temas: []
---

# Escolha do nome de arquivo Dockerfile

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Dockerfile para desenvolvimento](f403-m03-dockerfile-para-desenvolvimento.md)

← [Explicação do projeto do curso](../m02-pontape-inicial/f403-m02-a07-explicacao-do-projeto-do-curso.md) · [Escolha da imagem FROM](../m03-dockerfile-para-desenvolvimento/f403-m03-a02-escolha-da-imagem-from.md) →

## Transcrição revisada pela plataforma

Uma vez que temos múltiplos ambientes, podemos ter múltiplos arquivos de Dockerfile. Uma boa prática é deixar esses arquivos na raiz ou em uma pasta separada e nomeá-los, acrescentando um sufixo referente ao ambiente. Por exemplo, podemos ter um arquivo dockerfile.dev para ambiente de desenvolvimento, um arquivo dockerfile.prod para ambiente de desenvolvimento, um arquivo dockerfile.prod para ambiente de produção, um arquivo dockerfile.staging para ambiente de staging e um arquivo dockerfile.test para ambiente de testes, especificando para o ambiente que você quiser montar.

Contudo, tome cuidado, pois ter múltiplos arquivos de dockerfile dessa forma pode tornar os ambientes difíceis de manter, já que as regras acabam ficando segregadas. Se houver essa necessidade, podemos ter um arquivo Dockerfile.base para servir como base para os outros.

Assim, em cada um dos demais, teríamos um FROM apontando para a imagem em questão. Dentro desse dockerfilebase, teríamos um FROM apontando para a imagem que necessitamos para o nosso ambiente e, em seguida, geraríamos uma nova imagem, que seria a imagem base, usando o comando docker build -t [nome da imagem] -f [dockerfile.base]. Dessa forma, cada uma das imagens de desenvolvimento, de produção e de staging apontaria para essa imagem base, permitindo um ambiente mais unificado, com cada ambiente mantendo suas regras específicas no seu Dockerfile.

Vamos continuar nossa saga. Até a próxima.

## Transcrição

**[00:00]** Salve das Belezas! Uma vez que temos múltiplos ambientes, podemos ter múltiplos arquivos de Dockerfile. Uma boa prática é deixar esses arquivos na raiz ou em uma pasta separada e nomeá-los acrescentando um sufixo referente ao ambiente. Exemplo, podemos ter um arquivo dockerfile.dev para ambiente de desenvolvimento, um arquivo dockerfile.prod para ambiente de desenvolvimento, um arquivo dockerfile prod para ambiente de produção, um arquivo dockerfile staging para ambiente de staging, um arquivo dockerfile test para ambiente de testes. Enfim, especificando para o ambiente que você quiser montar. Mas tome cuidado, porque ter múltiplos arquivos de dockerfile dessa forma pode fazer os seus ambientes ficarem difíceis de se manter, porque as regras acabam ficando segregadas.

**[00:51]** Se há tanto essa necessidade, podemos ter um arquivo Dockerfile-base para ser a base para as outras. Assim, em cada uma das outras, teríamos um from apontando para a imagem em questão. Então, dentro desse dockerfilebase, teríamos um from apontando para a imagem que nós necessitamos para o nosso ambiente, e aí geraríamos uma nova imagem, que seria a imagem em base, usando o comando dockerbuild- t, nome da imagem menos f, docker file base ponto. Assim cada uma das imagens de desenvolvimento de produção de staging apontariam para essa imagem base e assim nós teríamos um ambiente mais unificado, e cada ambiente poderia ter as suas regras ali no seu Dockerfile.

**[01:53]** É isso aí, pessoal. Então, vamos continuar nossa saga. É isso aí, e até a próxima.

---

← [Explicação do projeto do curso](../m02-pontape-inicial/f403-m02-a07-explicacao-do-projeto-do-curso.md) · [Escolha da imagem FROM](../m03-dockerfile-para-desenvolvimento/f403-m03-a02-escolha-da-imagem-from.md) →
