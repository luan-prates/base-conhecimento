---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Executando a sua primeira aplicação em containers"
aula: 3
titulo: "Executando a aplicação"
duracao: "06:31"
status: transcrita
conteudo_id: 473
video_id: "634931fd-7060-474b-9887-69fafddaf58d"
temas: []
---

# Executando a aplicação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Executando a sua primeira aplicação em containers](dp05-m06-executando-a-sua-primeira-aplicacao-em.md)

← [Preparando o container pra aplicação](../m06-executando-a-sua-primeira-aplicacao-em/dp05-m06-a02-preparando-o-container-pra-aplicacao.md) · [Introdução](../m07-primeiros-passos-com-docker-images/dp05-m07-a01-introducao.md) →

## Transcrição

**[00:00]** Beleza, então agora o próximo passo é rodar a nossa aplicação. E para rodar a aplicação, eu preciso ter o código da aplicação. Só que tem um detalhe aqui muito importante. O container tem o isolamento de processo. Se eu executar aqui um ps-aux, eu só tenho aqui o meu processo rodando. ao x, cara, eu só tenho aqui o meu processo rodando, né? Eu tenho aqui o comando, mas assim que eu executei, ele listou, mas como eu já executei ele foi encerrado, né? Então eu só tenho esse processo aqui em execução, né? Então eu tenho o isolamento de processo e a nível de curiosidade aqui também, né? Se eu vir aqui, ó, e der um ps menos f, né? Se eu vir aqui, ó, e der um ps menos f, né? E verificar aqui, ó lá, cadê, cadê? Eu tenho aqui cadê? Deixa eu executar aqui de novo. Eu tenho aqui, cadê, cadê, cadê, cadê? Aqui, ó o Ubuntu, não, aqui é o Ubuntu desktop, ah, tá aqui, ó eu tenho aqui o bash rodando, não, aqui é o Ubuntu desktop, ah, tá aqui, ó, eu tenho aqui o Bash rodando, ó, aqui com o container de Steam, certo? Aqui é o meu container, mas junto com o isolamento de processo, eu tenho também o isolamento do meu sistema de arquivos, se eu der um ls aqui, ele tem ali o próprio sistema de arquivos tendo lá todas e todos os componentes da distribuição Ubuntu para rodar aqui de forma otimizada compartilhando o que é meu e tal eu não tenho aqui acesso ao código-fonte do projeto e aí tem duas coisas que eu poderia fazer aqui. Eu poderia vir aqui e dar um git clone, instalar o git aqui

**[01:46]** e tal, e pegar ali o projeto, já que, putz, eu tenho aqui acesso à internet e tal, eu poderia pegar aqui o projeto, ou eu posso utilizar um recurso do Docker, que é o Docker Copy, onde eu pego ali um diretório da minha máquina local ou um arquivo e envio para dentro de um container eu posso fazer isso utilizando o docker container copy então eu vou fazer isso eu vou entrar aqui no meu projeto em aula é a conversão temperatura srrc, certo? Aqui, ó, todo o código necessário para rodar a minha aplicação, eu vou pegar daqui e vou copiar para o meu container, aqui utilizando esse outro terminal.

**[02:33]** Para isso, eu vou executar aqui primeiro o docker container ls, para instalar aqui o meu container e pegar aqui, ó, o id, do meu container e pegar aqui ó o id e eu vou executar aqui o comando docker container copy aí eu vou colocar o id do meu não desculpa primeiro eu vou colocar aqui o diretório da minha máquina local que é sempre origem destino lá no caso eu vou copiar da minha máquina por container eu poderia também fazer do container para a minha máquina, no caso aqui eu vou colocar o diretório corrente, que é justamente tudo que tem aqui no meu diretório, para dentro aí sim do meu container, colocando aqui o id, depois dois pontos e colocar o diretório que eu vou fazer a cópia no caso aqui eu vou botar no barra app ele vai criar um diretório barra app lá no diretório raiz do container eu executo aqui olha lá ele fez a cópia mais ou menos ali é 20 megas e aqui se eu vir aqui agora dou um ls olha lá eu tenho o barra app aqui se eu entrar aqui agora, dou um ls, olha lá, eu tenho o barra app aqui.

**[03:56]** Se eu entrar aqui, barra app, está lá, eu tenho aqui todo o conteúdo do meu projeto agora dentro do meu container. Então, aqui no caso já tem aqui o NodeModules, que copiou também o NodeModules, porque ele copiou também o NodeModules, mas eu posso executar aqui o npm install, ele vai baixar ali as dependências, e agora vem aqui node server.js, executa, ó, servidor rodando na porta 8080. Então, se eu rodar aqui agora continuar a beleza eu tô rodando aqui agora a minha aplicação dentro aqui do container conseguimos fazer isso eu der um control c aqui encerra o processo se eu atualizar aqui também já foi ela não tá funcionando não deixa eu botar aqui mas eu posso rodar aqui de novo e aí beleza tá aqui ó rodando tudo no container novamente eu pegar aqui pf-ef tá aqui ó eu tenho meu bash rodando aqui ó minha aplicação rodando aqui de maneira isolada utilizando o container docker certo? bom legal então conseguimos aqui executar nossa aplicação utilizando container mas cara ficou esquisito né ficouz, cria ali o container com o Ubuntu, depois instala, parará, faz ali o copy, etc.

**[05:29]** Cara, é complexo, né? Imagina reproduzir isso sempre. Não fica muito diferente do que a gente faz hoje utilizando máquinas virtuais. Só vou ter ali o uso do processo isolado, sem um sistema operacional, mas executar, inicializar, é complexo. Eu tive que fazer todo esse processo. Então, de cara, a gente vê que essa não é a maneira correta de se trabalhar com o Docker. O ideal é que eu tenha todo o meu projeto, tudo que é necessário para executar o meu projeto, tudo que é necessário para executar o meu projeto em um file system, em um sistema de arquivo que o container vá lá, pegue, utilize para executar. E isso é o que? É a imagem de container, é a imagem docker como eu falei antes. Então agora chegou a hora da gente falar mais sobre imagens Docker para criar os nossos containers aí de uma maneira muito mais eficiente.

**[06:29]** Então, bora lá!

---

← [Preparando o container pra aplicação](../m06-executando-a-sua-primeira-aplicacao-em/dp05-m06-a02-preparando-o-container-pra-aplicacao.md) · [Introdução](../m07-primeiros-passos-com-docker-images/dp05-m07-a01-introducao.md) →
