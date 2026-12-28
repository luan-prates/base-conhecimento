---
tipo: aula
curso: "Analista de Dados"
disciplina: "Deploy na Google Cloud Platform (GCP) usando Cloud Run (projeto)"
modulo: "Ambientação e conceitos fundamentais"
aula: 4
titulo: "Instalando dependências + Docker no WSL"
duracao: "08:20"
status: transcrita
conteudo_id: 1075
video_id: "54fc1712-9bf2-440c-b58b-d0f189c80bf1"
temas: []
---

# Instalando dependências + Docker no WSL

[Analista de Dados](../../00-analista-de-dados.md) › [Deploy na Google Cloud Platform (GCP) usando Cloud Run (projeto)](../da31-deploy-na-google-cloud-platform-gcp-usando.md) › [Ambientação e conceitos fundamentais](da31-m01-ambientacao-e-conceitos-fundamentais.md)

← [Clonando um projeto do GitHub para o WSL](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a03-clonando-um-projeto-do-github-para-o-wsl.md) · [Acessando a Google Cloud Plataform (GCP)](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a05-acessando-a-google-cloud-plataform-gcp.md) →

Material: <https://drive.google.com/file/d/1y1iGIKKeObPYjzcp0dl61a-HWUZhqb2c/view?usp=sharing>

## Transcrição

**[00:00]** Fala pessoal, então vamos aqui agora instalar as dependências, as bibliotecas e tudo o que vai ser necessário para a gente estar aí utilizando e rodando o nosso programa e poder subir ele da forma adequada nas próximas aulas. Então, vindo aqui agora para a minha página, que ainda está no meu VS Code, que está aberto no Ubuntu, o que eu vou fazer? Eu vou abrir um novo terminal aqui, e aqui dentro, primeiro eu vou criar um ambiente virtual. Então, vamos botar um Python MVenv. Como eu estou no Ubuntu, provavelmente ele vai pedir o 3 aqui, então. Ah, mas eu vou ter que dar um update, eu acho. Vamos ver, vamos tentar instalar isso daqui, sem fazer o update do meu pacote de instalação primeiro.

**[00:50]** Eu vou ter que dar um comando aqui, sudo apt-get update, acho que é isso daqui. O que eu estou fazendo aqui? Eu estou dando um upgrade, na verdade, no meu pacote de instalação do Ubuntu. O que é o pacote de instalação do Ubuntu ou do Linux? É o pacote que a gente utiliza para instalar dependências, instalar programas no Ubuntu. Da mesma forma que a gente utiliza o pip para instalar bibliotecas, a gente utiliza o apt no Linux. Então, é isso que eu fiz agora. Antes ele não estava reconhecendo, então provavelmente agora eu vou conseguir dar aquele comando lá de gerar a minha... Deixa eu reinstalar o Python, isso aí, acho que agora eu consigo. Tá, perfeito, agora a gente consegue. E vamos instalar aí a nossa VAMP, nosso ambiente virtual para poder criar. Isso aqui que eu estou fazendo, vocês não precisam fazer.

**[01:43]** O que eu estou fazendo, na verdade, vocês precisam fazer a parte de dar o upgrade no pacote de instalação, o sudo apt-get update, aquele comando que vocês vão ter que usar. Mas esse de instalar o VAMP vocês não precisam porque não... Vocês não precisam utilizar o VAMP, eu estou usando ele aqui só porque eu quero deixar todas as dependências dessa minha aplicação que eu vou rodar isoladas para não ficar na minha máquina e ocupar ou implicar em outras aplicações minhas aqui da máquina. Feito isso, deixa eu só deletar essa parte aqui do VAMP porque ele criou ela errada, provavelmente, ele nem criou ela normalmente porque não tinha. E agora eu vou... Deixa eu ver se eu tenho só uma... Eu acho que eu não tenho o PIP também. Vou ter que instalar o PIP também, ele já até me dá a sugestão ali, sudo apt-install, só dá enter, ficou PIP, olha lá, vida fácil.

**[02:32]** Bem tranquilinho. Esperar ele instalar aí. Feito isso, ele completou aqui, agora vamos dar um PIP list só para ver. Beleza, ele está funcionando, vou dar um clear aqui. Agora sim, deixa eu fechar esse welcome aqui. O que eu vou fazer? Eu vou criar primeiro o meu Python VAMP. E aí sim, agora ele vai criar o VAMP corretamente ali. Lembrando pessoal, que aqui agora a gente está dentro do Ubuntu, então os comandos na linha de comando, assim como eu estou fazendo aqui no terminal, são comandos do Linux. Alguns comandos entre o Windows e o Linux são parecidos ou até iguais, mas nem todos. Então se vocês forem utilizar, fazer mais coisas aqui pela linha de comando e não estiverem entendendo esses comandos, é porque eles são comandos Linux.

**[03:24]** Então eles são um pouco diferentes do que a gente está acostumado a ver normalmente. Feito isso, o que eu vou fazer? Eu vou dar um search aqui, vou chamar o meu VAMP, vou entrar na pasta bin e vou dar um activate. Aí agora eu estou dentro do meu VAMP, vou dar um PIP list, fechou, ele não tem nada. Então o que eu vou fazer? Eu vou pegar aqui meu requirements e vou instalar tudo isso aqui que é o que eu preciso para rodar minha aplicação. E agora ele vai começar a instalar esses pacotes aqui que vão ser necessários para a gente estar rodando a aplicação. Então é importante que esse arquivo requirements exista na aplicação, principalmente quando a gente vai estar utilizando um container aí. Porque aí vai ser fundamental, vai ser obrigatório existir esse arquivo que dentro do container a gente vai empacotar todas essas bibliotecas.

**[04:11]** Mais para frente nas próximas aulas eu vou estar explicando, vou dar uma abordada aí nos conceitos de container e docker para explicar um pouquinho melhor como funciona essa ferramenta. Feito isso pessoal, ele terminou aqui, vou dar um clear, sempre para manter limpo ali. E aí vamos dar um PIP list, podem ver que agora tem bem mais coisas. E agora o que eu vou tentar fazer? Eu vou tentar rodar minha aplicação dentro aqui da minha máquina virtual, dentro do meu Ubuntu. Vamos ver o que vai acontecer. Permission denied. Deixa eu ver o que tem aqui. Tá, ele está reclamando da porta que eu estou rodando aqui, vamos trocar ela aqui embaixo. Aqui vamos botar 8080. 80 só é a porta padrão para o container, que eu vou explicar isso depois para vocês também.

**[04:59]** Vamos de novo. Eita, fechou. Agora ele abriu um link, não open. Deixa eu abrir aqui na outra tela para vocês. Isso aqui, ele está rodando aqui, 8080, a porta que eu escolhi, está rodando essa aplicação. Essa vai ser a aplicação que a gente vai estar subindo para a Google Cloud. Então vai ser essa aplicação aqui que a gente vai botar lá. E aí qualquer pessoa com aquele link vai poder acessar essa aplicação por meio da internet, estando hospedado no Google. Fechou isso aqui, beleza. E o que mais que eu vou instalar aqui agora? Eu vou instalar o Docker. Eu não vou falar ainda o que é o Docker, o objetivo dessa aula é instalar as dependências, que a gente vai precisar para poder fazer o nosso processo de deploy da aplicação.

**[05:52]** Então por enquanto eu vou só deixar assim, eu não vou explicar ainda o que é Docker. Então eu vou pedir para que vocês só sigam esse passo. Vocês veem na internet aqui, digitem Docker install. Eu vou mostrar para vocês como é que a gente vai instalar. Install Docker Engine on Ubuntu. Então por enquanto a gente vai só instalar o Docker e aí mais para frente eu vou dar uma abordada sobre o que é o Docker. Entrando aqui, essa é a documentação oficial do Docker, vocês podem ver aqui que está nela. O que eu quero que a gente venha é aqui nesse install method, installation method. E aí o primeiro item é o que nos importa aqui, install using the apt repository. E aí esse texto todo aqui a gente vai pegar e vai colar aqui. Só colei, exatamente colei e ENTER.

**[06:37]** É isso. Agora ele vai instalar o Docker. Está sendo feita a instalação aqui, vamos aguardar concluir. Fechou, terminou aqui. A gente vai voltar ali na página da instalação e logo aqui embaixo tem mais um campo que a gente vai passar. Olha, esse daqui. Clica aqui para copiar, volta aqui e cola de novo. Dá um ENTER. Dá um CONCORD ali, dá um YES, um Y. E aqui agora o que eu estou fazendo? Eu estou instalando o Docker. Mas a gente vai parar aqui daí, só vai concluir a instalação do Docker. Verificar se deu tudo certo, se instalou o Docker certinho. Nas próximas aulas a gente está dando continuidade ao nosso desenvolvimento. E mais para frente eu vou explicar melhor como funciona o Docker e o sistema de containerização. Fechou, vamos dar um docker ps aqui.

**[07:25]** Fechou ali então a instalação. Eu dei um CLEAR aqui na minha tela, mas a instalação foi concluída. E para a gente verificar que a instalação foi concluída, é só digitar o comando docker ps. Bota no sul do docker ps. Tá, fechou. A gente vendo isso aqui, a gente percebe que o nosso Docker instalou corretamente. Por quê? Porque aqui quando eu digito um docker ps, ele está listando os meus containers. Só que como eu não tenho nenhum container ainda, não aparece nada. Só está aparecendo o título da tabelinha ali. Container ID, Image, Command, Created, Status, Ports, Names. Esses são os dados dos nossos containers. Mas como eu não tenho nenhum container ainda, então a gente não mostra nada para a gente ainda. Mas mais para frente a gente vai estar criando o nosso container. E aí vocês vão ver mais para frente quando eu der um docker ps, vai aparecer as informações ali do nosso container.

**[08:14]** Mas isso fica para a aula que a gente for falar sobre a nossa containerização, tá? Então até a próxima aula pessoal!

---

← [Clonando um projeto do GitHub para o WSL](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a03-clonando-um-projeto-do-github-para-o-wsl.md) · [Acessando a Google Cloud Plataform (GCP)](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a05-acessando-a-google-cloud-plataform-gcp.md) →
