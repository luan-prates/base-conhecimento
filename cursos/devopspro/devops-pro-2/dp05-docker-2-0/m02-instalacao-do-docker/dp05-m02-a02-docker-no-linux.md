---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Instalação do Docker"
aula: 2
titulo: "Docker no Linux"
duracao: "05:57"
status: transcrita
conteudo_id: 460
video_id: "3c2d1914-6a00-493d-b493-76692d9d8139"
temas: []
---

# Docker no Linux

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Instalação do Docker](dp05-m02-instalacao-do-docker.md)

← [Introdução](../m02-instalacao-do-docker/dp05-m02-a01-introducao.md) · [As opções para usar Docker no Windows](../m02-instalacao-do-docker/dp05-m02-a03-as-opcoes-para-usar-docker-no-windows.md) →

## Transcrição

**[00:00]** Vamos começar então com a instalação no Linux. A instalação no Linux é muito simples. Eu, Fabrício, recomendo que você instale no Linux utilizando o Docker Engine direto, a instalação nativa do Docker no Linux. Você pode utilizar também o Docker Desktop, mas eu considero que utilizar o Docker Desktop no ambiente Linux, você vai instalar mais coisas do que deve, vai deixar o seu sistema mais pesado, então, cara, vai no Docker Engine que funciona, ok? Aqui eu vou utilizar o Ubuntu 22.04, mas você pode utilizar a instalação em qualquer sistema operacional, a gente vai ver aqui no manual, certo? Então, eu vou abrir aqui a tela, eu tenho uma instalação do Ubuntu 22.04 limpa, não tem nada instalado aqui, só instalei o Google Chrome.

**[00:50]** E eu vou fazer o seguinte, eu vou abrir aqui o Google Chrome e a gente vai na documentação do Docker. Então eu venho aqui e vou colocar aqui Docker engine install, dessa forma aqui, certo? E aqui ele vai me direcionar para a instalação, o manual de instalação do docker engine. E como você pode ver aqui, deixa eu aumentar aqui o zoom, vamos usar o atalho, né? aqui o zoom, vamos usar o atalho, né? Como você pode ver aqui, eu posso instalar aqui em diversas distribuições Linux diferentes. Posso instalar no Raspberry Pi, posso instalar aqui Red Hat, Fedora, Debian, CentOS, mas a gente vai aqui no Ubuntu.

**[01:38]** Pô, Fabrício, tem o QI Linux, tem o Pop!OS e tal. Cara, todos eles são baseados em distribuições Ubuntu, né? Ele é baseado no Ubuntu, então você vai na instalação aqui do Ubuntu. Se não tiver aqui a sua distribuição, você vai ver em qual ela é baseada e você vai nela, certo? Beleza, então aqui embaixo tem todo o passo a passo de instalação, certo? Começando aqui, ó. E o que eu vou fazer aqui primeiro? Primeiro, eu vou ter que atualizar aqui a minha lista de pacotes. Vamos seguir aqui cada um desses comandos. Então, eu vou abrir aqui o terminal, certo? E é realmente passo a passo, seguindo aqui a instalação.

**[02:25]** Beleza? Então, vou executar aqui o apt update. Ele vai fazer aqui o processo de atualização no repositório. Se eu colocar a senha certa, né? Aí, beleza. Aqui, já está fazendo. Eu vou pegar aqui o próximo comando. Certo? E vou um a um aqui com você vou executar beleza deixa eu ver aqui a aqui de algum problema vou botar aqui o fix book install a gente fazer a instalação a deixa eu ver aqui o que que eu... Ah, putz, tem que estar aqui como sudo, né? Tem que estar como root. Executo.

**[03:11]** Beleza. Ok. Aí agora aqui eu vou fazer a instalação. Ok, funcionou. Agora eu vou instalar aqui a chave. Vamos lá. Beleza. eu vou instalar aqui a chave e o repositório. Beleza. Aqui eu faço um update para atualizar aqui meus repositórios.

**[04:01]** E aqui embaixo eu faço a instalação. Executo aqui. E ele vai fazer a instalação do docker pra mim deixei terminar aqui o processo você vê que é muito simples é realmente seguir a documentação eu vou colocar o link dessa documentação aí embaixo junto com o vídeo pra você já clicar e ir direto então deixa ele terminar aqui a instalação então agora eu dou um clear aqui e eu executo aqui ó docker tá lá o docker instalado para mim só que tem um problema se eu executar aqui docker container ls que é um comando para listar os containers e a gente vai ver isso depois, ele vai falar ali que eu não tenho permissão de acesso.

**[04:49]** Então, eu teria que executar esse cara aqui como sudo, como root. E, putz, não é legal fazer isso, colocar sempre com o sudo na frente e tal. E para isso, para fazer com que eu tenha acesso ao Docker SOC, a comunicação com o Docker D, eu tenho que vir aqui na documentação e aqui embaixo eu tenho o Linux Post Install, onde ele mostra exatamente que eu tenho que criar o grupo Docker e adicionar o meu usuário nesse grupo. No caso aqui, esse grupo já existe. Eu adiciono aqui o meu usuário no grupo docker e aí beleza, eu vou conseguir utilizar. Se eu executar o comando aqui de novo, vai continuar sem permissão.

**[05:37]** Por quê? Porque eu tenho que logar novamente. Então eu venho aqui, su Fabrício Veronese, ele vai pedir aqui a minha senha beleza e aí eu posso ver aqui docker container ls já está funcionando então esse é o passo a passo para a instalação do docker engine

---

← [Introdução](../m02-instalacao-do-docker/dp05-m02-a01-introducao.md) · [As opções para usar Docker no Windows](../m02-instalacao-do-docker/dp05-m02-a03-as-opcoes-para-usar-docker-no-windows.md) →
