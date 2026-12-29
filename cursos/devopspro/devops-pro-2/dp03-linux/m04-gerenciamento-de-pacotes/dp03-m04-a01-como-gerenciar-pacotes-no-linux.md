---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Linux"
modulo: "Gerenciamento de Pacotes"
aula: 1
titulo: "Como gerenciar pacotes no Linux"
duracao: "08:51"
status: transcrita
conteudo_id: 17
video_id: "16c71d68-86fd-488a-975b-83db67730481"
temas: []
---

# Como gerenciar pacotes no Linux

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Linux](../dp03-linux.md) › [Gerenciamento de Pacotes](dp03-m04-gerenciamento-de-pacotes.md)

← [Como funciona os pontos de montagem no Linux](../m03-pontos-de-montagem/dp03-m03-a01-como-funciona-os-pontos-de-montagem-no-linux.md) · [Gerenciamento de processos no Linux](../m05-gerenciamento-de-processos/dp03-m05-a01-gerenciamento-de-processos-no-linux.md) →

## Transcrição

**[00:00]** Para instalar uma aplicação no Windows é relativamente simples. Eu pego lá um executável, um arquivo MSI, um arquivo de instalação, executo lá a instalação e normalmente é next, next, next, finish, e está lá tudo instalado magicamente. No Linux é um pouquinho diferente, porque muitas vezes as aplicações que são executadas no Linux utilizam bibliotecas compartilhadas. Você tem algumas dependências de pacotes e normalmente isso não é algo fácil de lidar. Um exemplo aqui, um desenvolvedor que vai fazer a instalação do VS Code. utilização do VSCode. Normalmente o VSCode e outras aplicações utilizam outras bibliotecas que podem estar ou não no seu sistema operacional já. E lidar com essas dependências não é muito simples. Para isso surgiram os gerenciadores de pacote. O Deian ou sistemas operacionais distribuições Linux baseadas no debian utilizam o dpkg para gerenciamento de pacote e distribuições Linux baseadas no redhat usam o RPM então vamos dar uma olhada aqui como executar a instalação utilizando o gerenciador de pacote no caso aqui eu estou utilizando o pop os o vídeo é baseado em uma distribuição utilizando o debian então eu vou utilizar aqui o dpkg se você tiver aí uma distribuição que utilize o redhat

**[01:42]** como base você vai utilizar o RPM bastante parecido mas aqui eu vou focar em soluções ou melhor em distribuições que utilizam o Debian então primeira coisa é baixar o pacote todo o pacote de que utilizo dpkg ele tem aí o final a extensão .deb eu vou instalar aqui no caso o vs code vou ver aqui em code.visual studio certo e vou fazer o download aqui ó do .deb no caso do red hat fedora você vai utilizar aqui o rpm vem aqui vou fazer o download ele vai começar a fazer aqui o download vamos esperar e terminar terminou eu quero manter esse cara e eu vou agora para minha linha de comando vou vir aqui opa vou vir aqui em downloads ls tá lá o meu arquivo para fazer instalação então vem aqui sudo dpkg-i, boto aqui code, ele vai pedir minha senha, e ele vai fazer a instalação para mim do VS Code.

**[02:57]** Está lá, beleza. Se eu executar aqui, está aqui o code funcionando deixa eu fechar aqui se eu vir aqui, code, está aqui o vs code funcionando para mim, certo? agora eu posso também desinstalar caso eu queira vem aquiaz vai dar certo dpkg-i ou melhor menos r pra poder fazer a remoção certo? menos i pra instalar certo? como eu fiz aqui e o menos r para remover se eu vir aqui agora code ah não tem o VS Code. Se eu quiser instalar novamente, se eu voltar o meu VS Code, senão eu vou ficar sem VS Code, ele vai fazer a instalação novamente, olha lá, voltou o meu VS Code. Então, eu posso utilizar o dpkg para instalar ou remover um pacote um programa utilizando o pacote.deb só que essa forma de gerenciar o pacote é meio ruim né porque eu

**[04:38]** preciso ter o arquivo.deb na minha máquina tem que tenho que fazer download desse cara. E se eu pudesse instalar direto de um repositório, sem ter que baixar nada, sem ter que baixar arquivo .deb, nada disso, utilizando repositórios de aplicações. Para isso eu tenho outro gerenciador de pacote que é o apt ou o i1. O apt para distribuições baseadas em Debian e o i1 para aplicações, ou melhor, distribuições baseadas em Red Hat. Vamos ver como é que utilizo agora o apt e o i1. No caso aqui eu só vou utilizar o apt, mas você pode utilizar o i1 aí na sua distribuição baseada em Red Hat, certo?

**[05:26]** Vamos lá. Bom, aqui no caso eu vou fazer a instalação do Node.js. E o primeiro passo aqui é atualizar os meus repositórios que eu tenho aqui registrados no meu sistema operacional. Para isso, eu utilizo o sudo apt-update. Ele vai atualizar todos os repositórios que eu tenho aqui no meu sistema operacional. Certo? Dou um click. E agora, eu consigo executar aqui o sudo apt-install-node.js. Olha lá. ele vem aqui e instala para mim no caso eu já até tinha aqui instalado o node.js então vem aqui ó node.js já tenho o node aqui rodando na minha máquina mas caso eu queira remover eu tenho aqui o sudo apt remove node.js vai perguntar se eu quero remover quero lá e instala pra mim o node tudo isso sem baixar nada sem fazer nada em relação a processo de download de pacotes e vai lá ver os repositórios que onde tem disponível o Node eu posso fazer essa busca também utilizando o sudo apt-search Node.js

**[07:09]** ele faz a busca para mim aqui ó o que que ele tem de disponível eu posso buscar outras coisas também por exemplo sudo apt-search obs aqui ó ele vai pesquisar para mim onde é que tem o OBS, mas caso eu não tenha aqui disponível o OBS, que eu acho que até o caso aqui eu não tenho ele, deixa eu fazer aqui um grep também, aqui ó, grep, OBS, aqui ó, deixa eu ver, ah, tem aqui no caso o Os tem tem acho que não mas vamos lá caso eu não tenha eu posso adicionar um repositório e para isso eu vou procurar aqui ó o bs studio né que é o software que eu uso aqui para gravar aqui o vídeo, eu posso utilizar o comando add apt repository, o repositório, e executar aqui sudo apt update para atualizar a lista de repositórios e fazer a instalação do meu OBS Studio caso eu queira.

**[08:25]** Então se você quiser fazer uma instalação que você não tenha ali na sua lista de repositórios disponível esse pacote, você pode procurar um repositório que tenha esse pacote ou essa aplicação que você queira e fazer a instalação tudo isso utilizando o apt. No caso, se você estiver utilizando uma distribuição baseada em Red Hat, você vai utilizar o I1.

---

← [Como funciona os pontos de montagem no Linux](../m03-pontos-de-montagem/dp03-m03-a01-como-funciona-os-pontos-de-montagem-no-linux.md) · [Gerenciamento de processos no Linux](../m05-gerenciamento-de-processos/dp03-m05-a01-gerenciamento-de-processos-no-linux.md) →
