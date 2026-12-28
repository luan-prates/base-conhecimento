---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Pontapé inicial"
aula: 1
titulo: "Introdução"
duracao: "05:00"
status: transcrita
conteudo_id: 14671
video_id: "f30b8998-70fc-46fd-b930-2290d3b9f754"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Pontapé inicial](f403-m02-pontape-inicial.md)

← [Código fonte](../m01-codigo-fonte/f403-m01-a01-codigo-fonte.md) · [Qual utilizar Docker Desktop ou Docker Engine](../m02-pontape-inicial/f403-m02-a02-qual-utilizar-docker-desktop-ou-docker-engine.md) →

## Transcrição revisada pela plataforma

Seja bem-vindo a mais este módulo do Cursos Full Cycle. Meu nome é Luiz Carlos, sou CTO e professor na Full Cycle. Trabalho com Docker desde 2017 e já fui premiado com o título de Docker Captain pela Docker Inc., em grande parte devido ao meu trabalho em ensinar Docker voltado para desenvolvimento. Neste curso, exploraremos o uso do Docker no ambiente de desenvolvimento.

Embora a ideia original do Docker tenha surgido para garantir que "a máquina funciona", os ambientes de desenvolvimento e produção possuem peculiaridades distintas. Na produção, buscamos uma imagem pequena, segura e rápida. No ambiente de desenvolvimento, o tamanho reduzido não é uma prioridade, pois podem ser necessárias inúmeras ferramentas para codificação, depuração, testes e outras atividades. Mesmo que as imagens e os containers Docker para desenvolvimento tendam a ser maiores, é importante manter a semelhança com o ambiente de produção para evitar surpresas na publicação do software. Além disso, é possível desenvolver imagens de desenvolvimento que sejam seguras e rápidas.

O objetivo deste curso é preparar você para montar o melhor ambiente de desenvolvimento para sua aplicação, independentemente da stack utilizada. Aprofundaremos os fundamentos do Docker e compartilharemos dicas e boas práticas para configurar adequadamente o ambiente de desenvolvimento de um projeto. Ao final, você estará apto a aplicar os conceitos abordados e compreender a importância de um ambiente de desenvolvimento bem configurado, especialmente em projetos de grande relevância, reduzindo os problemas comuns do dia a dia.

Inicialmente, abordaremos a preparação do Docker para qualquer sistema operacional, apresentando opções de instalação como Docker Desktop e Docker Engine, além das configurações necessárias para deixá-lo preparado para o desenvolvimento. No capítulo 2, focaremos na criação de um Dockerfile para desenvolvimento, discutindo desde a escolha da imagem e o uso de instruções até o estabelecimento de usuário e as instruções command e entry point. No capítulo 3, dedicaremos atenção ao Docker Compose para desenvolvimento, explorando fundamentos das configurações do arquivo YAML, processo de build, contexto, volumes, depends on, healthcheck, configurações de argumentos, variáveis de ambiente e novas instruções como watch, extends, include e profiles. No capítulo 4, aprenderemos a utilizar de forma eficiente os comandos Docker e Docker Compose para gerenciar imagens e containers, incluindo o acesso aos containers como root, a inspeção e a cópia de arquivos.

No capítulo 5, vamos focar em montar o ambiente de desenvolvimento com o Dev Container no VS Code. Veremos como configurar o ambiente de desenvolvimento com o Dev Container, como sincronizar o código fonte com o container e como adaptar a IDE para o seu ambiente de desenvolvimento.

Já no último capítulo, capítulo 6, vamos montar o ambiente de desenvolvimento usando uma IDE da JetBrains e também vou abordar o uso de outras IDEs para montar o ambiente de desenvolvimento Docker.

Essa é a nossa pauta. Espero que tenham apreciado essa proposta. Prosseguiremos nessa jornada para o desenvolvimento, e estou certo de que isso transformará a forma como você trabalha. Se você implementar o que será apresentado neste curso, dificilmente desejará desenvolver suas aplicações sem Docker. Então, vamos em frente!

## Transcrição

**[00:00]** Salve, Deus, beleza? Seja bem-vindo a mais este módulo do Cursos Full Cycle. Meu nome é Luiz Carlos, sou CTO e professor aqui na Full Cycle. Já trabalho com Docker desde 2017 e já fui premiado com o título de Docker Captain pela Docker Inc. E um dos principais motivos dessa premiação é todo o meu trabalho em ensinar Docker voltado para desenvolvimento. E juntos nós vamos trilhar por esse curso de Docker para desenvolvimento. Nesse momento, nós já sabemos que Docker e containers são algo essencial para o nosso trabalho e para a nossa carreira. Acredito aqui que ninguém tem dúvidas sobre isso. Mas, quando falamos sobre esse assunto, podemos falar sobre Docker aplicado a, no mínimo, dois ambientes, desenvolvimento e produção. Claro que a ideia do Docker surgiu para acabar com aquela máxima dinâmica, a máquina funciona. Mas, apesar de correlacionados, os dois ambientes têm as suas peculiaridades. Enquanto para a produção queremos uma imagem pequena, segura e rápida, para desenvolvimento não necessariamente queremos uma imagem pequena, porque em desenvolvimento podemos precisar de inúmeras ferramentas que ajudarão na codificação, debug, testes, entre outras coisas.

**[01:22]** Agregando essas funcionalidades, a tendência é que a imagem e containers docker fiquem maiores do que a de produção. Mesmo assim, podemos preservar a semelhança entre os dois ambientes evitando surpresas ao publicar o software. Além disso, também podemos ter imagens voltadas para desenvolvimento que são seguras e rápidas. O meu objetivo com esse curso é preparar você para montar o melhor ambiente de desenvolvimento para sua aplicação, não importando qual stack você trabalha. Vamos aprofundar ainda mais nos fundamentos de Docker, além de compartilhar várias dicas e boas práticas para preparar todo o ambiente de desenvolvimento de um projeto.

**[02:10]** Ao final desse curso, você saberá aplicar os conceitos aplicados e também entenderá a importância de ter um ambiente de desenvolvimento bem configurado, especialmente em projetos valiosos. Assim, você não vai perder mais tempo configurando sua máquina para rodar a sua aplicação. Com o que veremos aqui, todos os seus amigos e colegas de trabalho irão experienciar o mesmo ambiente, diminuindo aqueles velhos ruídos conhecidos e problemas do dia a dia de trabalho. Essa é a emenda desse curso. Nós vamos começar preparando o Docker para qualquer sistema operacional. Eu vou falar das opções de instalação, como o Docker Desktop ou Docker Engine. E também faremos algumas configurações para deixar o Docker preparado para desenvolvimento.

**[03:00]** No capítulo 2, vamos focar em montar um Dockerfile para desenvolvimento. Veremos fundamentos desde a escolha da imagem, uso de algumas instruções, estabelecimento de usuário e as instruções command e entry point. Já no capítulo 3, vamos focar em montar um Docker Compose para desenvolvimento. docker-compose para desenvolvimento. Veremos alguns fundamentos das configurações do arquivo YAML, de como realizar build, contexto, volumes, depends on, health check e algumas configurações de argumento e variáveis de ambiente, assim como novas instruções como watch, extends, include e profiles. No capítulo 4, vamos aprender a ser eficientes usando os comandos Docker e Docker Compose para gerenciar as imagens e os containers no dia a dia.

**[03:55]** Vamos aprender a acessar os containers como root, a inspecionar os containers, copiar arquivos de containers, entre outras coisas para o dia a dia de trabalho. No capítulo 5, vamos focar em montar o ambiente de desenvolvimento com o DevContainer no VS Code. Veremos como configurar o ambiente de desenvolvimento com o DevContainer, como sincronizar o código fonte com o container e a como adaptar a IDE para o seu ambiente de desenvolvimento. Já no último capítulo, capítulo 6, vamos montar o ambiente de desenvolvimento usando uma IDE da JetBrains e também eu vou falar sobre o uso de outras IDEs para montar o ambiente de desenvolvimento Docker. Essa é a nossa pauta. E aí, pessoal, curtiram essa pauta?

**[04:42]** Pois é, vamos seguir aqui nessa saga para desenvolvimento. Eu tenho certeza que isso vai mudar a forma como você trabalha. Se você implementar isso que vai estar aqui no curso, você nunca mais vai querer desenvolver as suas aplicações sem docking. Então, simbora lá!

---

← [Código fonte](../m01-codigo-fonte/f403-m01-a01-codigo-fonte.md) · [Qual utilizar Docker Desktop ou Docker Engine](../m02-pontape-inicial/f403-m02-a02-qual-utilizar-docker-desktop-ou-docker-engine.md) →
