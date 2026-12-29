---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 18
titulo: "Imagens Distroless Introdução"
duracao: "05:27"
status: transcrita
conteudo_id: 609
video_id: "60b496aa-c5f0-458e-a20d-da8d60e79222"
temas: []
---

# Imagens Distroless Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Linux Capabilities e Docker Privileged - Prática](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a17-linux-capabilities-e-docker-privileged-pratica.md) · [Imagem Distroless na Prática](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a19-imagem-distroless-na-pratica.md) →

## Conteúdo

Página da Chainguard:
 https://www.chainguard.dev/

## Transcrição

**[00:00]** Agora, vamos falar sobre um outro ponto aqui em relação à segurança no seu ambiente. E esse aqui é um assunto mais delicado, porque é legal, eu já utilizei, vejo ali feedbacks positivos, outros negativos em relação à adoção, que é a imagem distroless. O que é uma imagem distroless? Quando nós criamos uma imagem de container, nós estamos sempre ali utilizando uma imagem distros. Quando nós criamos ali uma imagem de container, nós estamos sempre ali utilizando uma imagem como base. E essa imagem, ela tem uma distribuição Linux como base também. Nós já utilizamos aqui imagem com o Debian como base, com o Ubuntu, com o Alpine. Nós verificamos lá o scan de vulnerabilidades e vimos que colocando o Alpine, ele acaba tendo menos vulnerabilidade, estava até zerado.

**[00:49]** Por quê? Porque o Alpine é uma distribuição Linux que tem ali o mínimo necessário para executar a aplicação ou o ambiente. E aí com isso você tem o mínimo de pacotes instalados. E quanto menos pacotes, você tem menos possibilidades de vulnerabilidade, porque você tem menos elementos para ter algum bug ou ter uma vulnerabilidade. E como a gente sabe, o sistema operacional é formado pelo kernel do Linux. O sistema operacional Linux é formado pelo kernel, por aplicações bibliotecas que formam a distribuição. Mas o conceito de imagem distro, vem justamente para que você crie uma imagem sem distribuição nenhuma. E aí, brother, essa imagem, ela tem ali realmente o mínimo necessário para rodar a aplicação não tem gerenciador de pacote normalmente não tem bash tem ali realmente cara o básico do básico e por que eu digo que essa abordagem ela é positiva e ao mesmo tempo ela pode ser negativa porque o fato de não ter uma distribuição você não tem gerenciador de pacote você não tem ferramentas de terminal você não tem diversos pacotes também que te ajudam na hora de fazer um troubleshoot como é que você vai verificar aí um elemento de rede uma comunicação de rede se você não tem um ping ou se você não tem ali outras ferramentas ou pior que você nem consegue instalar esse tipo de pacote esse tipo de ferramenta se eu não tenho um

**[02:31]** gerenciador de pacote e aí você tem a vantagem de que realmente você não tem ali é uma distribuição você tem muito menos pacotes e com isso você é aí sujeita a muito menos vulnerabilidades, mas na hora que o cenário fica mais complexo, você tem que verificar o que está acontecendo, fazer comunicação, você vai ter que utilizar outros containers para fazer esse teste, e não internamente no container que está executando a aplicação. E isso pode ser um problema. Mas, cara, quer dizer que você não vai utilizar? De forma nenhuma. Você pode utilizar sabendo que isso pode acontecer. E aí, o seu workflow para resolver problemas, para executar troubleshoots, vai ser diferente. Porque você tem que saber que você não necessariamente vai conseguir executar as operações no container que está executando o processo.

**[03:22]** Mas, beleza. Como é que a gente faz para criar uma imagem distroles hoje quando a gente fala em imagem distroles nós temos aqui a deixa eu ver se tá aparecendo aqui nós temos a chain of guard que é justamente uma empresa que trabalha criando imagens com base distroles. Eles utilizam uma distribuição chamada Wolf. Deixa eu pegar até aqui na documentação. Aqui, eles usam uma imagem chamada Wolf, que é um Linux andistro. É uma distribuição que não é uma distribuição. Que tem justamente o objetivo de trabalhar de uma forma distro, onde você tem ali realmente o mínimo do mínimo necessário.

**[04:14]** E aí, Caio, você verificando aqui, você consegue ver a diferença que é você utilizar esse tipo de imagem aqui. A quantidade de CVS que chega a zero aqui o tamanho o tempo aqui que é em horas então eles entregam aqui bastante versões de imagem e se você quiser trabalhar com imagens distros eu recomendo que você utilize as imagens da Chain Guard se você aqui ó aqui embaixo cadê cadê cadê aqui na documentação aqui você tem é cadê papapá que deixa eu ver aqui deixou aqui embaixo deixa eu pegar aqui o link mas aqui ó você tem ó diversas imagens aqui disponíveis ó é do it postg, MariaDB, Go, Python, Node, PHP.

**[05:09]** Tem diversas imagens que você pode utilizar. Inclusive, a gente vai utilizar essa aqui do Node para atualizar a nossa aplicação, a nossa imagem aqui, nosso projeto. Certo? Então, vamos fazer isso agora no próximo vídeo.

---

← [Linux Capabilities e Docker Privileged - Prática](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a17-linux-capabilities-e-docker-privileged-pratica.md) · [Imagem Distroless na Prática](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a19-imagem-distroless-na-pratica.md) →
