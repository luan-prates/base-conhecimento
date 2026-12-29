---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 1
titulo: "Introdução"
duracao: "03:53"
status: transcrita
conteudo_id: 592
video_id: "f9f508e9-3fe8-480a-8b0d-c32491d56f63"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Quiz 11](../m26-quiz-11/dp05-m26-a01-quiz-11.md) · [Docker Scout - Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a02-docker-scout-introducao.md) →

## Conteúdo

Repositório do Projeto:
 https://github.com/KubeDev/projeto-caotico

## Transcrição

**[00:00]** Fala aí, beleza? Olha só, nesse capítulo aqui nós vamos falar sobre um assunto muito importante e que muitas vezes também é ignorado. Nós vamos falar sobre segurança e qualidade. Porque não adianta só você codificar, criar lá o seu software, com todos os seus design patterns lindos e maravilhosos. Mas, cara, na hora de você você colocar sua aplicação no ar, ela tem problemas de vulnerabilidade, falhas de segurança, porque isso abre brechas para muitos problemas como invasão, indisponibilidade da aplicação e também prejuízo. Então, o profissional que quer ser diferenciado no mercado de tecnologia, capaz de entregar soluções com Docker, com Kubernetes, com Cloud, soluções que vão fazer a diferença na sua carreira, cara, você precisa entender sobre segurança e entender como corrigir problemas de vulnerabilidade.

**[01:01]** Então, esse capítulo aqui é importante para você e dedicado a isso. É importante também te explicar que quando a gente fala em vulnerabilidade, muita gente acha que assim, ah, eu vou rodar lá um Sonar Cube para verificar o meu código, né? Se quer injection e tal, e está tudo certo. E não é bem assim. Porque conforme nós vamos desenvolvendo software, criando aplicações, nós utilizamos diversos pacotes, diversas bibliotecas, diversos recursos do sistema operacional. E todos esses recursos, bibliotecas, são desenvolvidos por alguém e também tem seus bugs e suas vulnerabilidades. Então, nós temos que nos preocupar, sim, com o código que a gente desenvolve, mas também com o que a gente utiliza.

**[01:49]** Então, aqui eu vou falar sobre verificação de pacotes da linguagem que você utiliza, de bibliotecas que você utiliza, e também vamos falar sobre segurança e pacotes do seu sistema operacional. configuranças e pacotes do seu sistema operacional, porque a imagem a gente já viu que nada mais é do que um sistema de arquivos e quando você tem ali o sistema de arquivos de um sistema operacional, de uma distribuição Linux, porque a gente utiliza isso também na imagem de container, isso também pode ter vulnerabilidade. Então eu vou mostrar para você sobre essas vulnerabilidades de pacote, essas vulnerabilidades de sistema operacional, eu vou mostrar para você como escanear, descobrir essas vulnerabilidades e também, é claro, como corrigir, certo?

**[02:37]** A gente vai fazer isso na prática. E eu também vou mostrar um recurso irado, que é a assinatura de imagens, para você ter a garantia de que a imagem que está sendo utilizada para criar um container no seu ambiente de produção no seu ambiente homologação no seu ambiente corporativo é realmente uma imagem feita por você ou pela pipeline ferramenta que você tá utilizando para criar imagens, certo? Então, vamos lá entender mais como corrigir problemas de vulnerabilidade e trazer mais segurança para o nosso ambiente. Mas antes, deixa eu apresentar para você aqui, qual vai ser o projeto que a gente vai utilizar. Aqui o projeto, eu coloquei um nome sugestivo, que é Projeto Caótico.

**[03:23]** Ele é uma aplicação aqui em Node.js, simplona, e aqui eu coloquei diversos problemas de vulnerabilidade de segurança. Coloquei pacotes desatualizados, coloquei o meu Dockerfile utilizando recursos antigos, que eu tenho ali já correções detectadas. recursos antigos que eu tenho ali já correções detectadas. Então, cara, isso aqui vai ser um exemplo fantástico para você ver como resolver problemas, certo? De vulnerabilidade.

---

← [Quiz 11](../m26-quiz-11/dp05-m26-a01-quiz-11.md) · [Docker Scout - Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a02-docker-scout-introducao.md) →
