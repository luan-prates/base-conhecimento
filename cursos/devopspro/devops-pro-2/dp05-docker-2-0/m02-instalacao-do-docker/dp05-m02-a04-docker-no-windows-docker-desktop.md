---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Instalação do Docker"
aula: 4
titulo: "Docker no Windows - Docker Desktop"
duracao: "09:55"
status: transcrita
conteudo_id: 462
video_id: "83206e29-cdba-464b-91cb-f5b60741038c"
temas: []
---

# Docker no Windows - Docker Desktop

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Instalação do Docker](dp05-m02-instalacao-do-docker.md)

← [As opções para usar Docker no Windows](../m02-instalacao-do-docker/dp05-m02-a03-as-opcoes-para-usar-docker-no-windows.md) · [Docker no Windows - Rancher Desktop](../m02-instalacao-do-docker/dp05-m02-a05-docker-no-windows-rancher-desktop.md) →

## Transcrição

**[00:00]** Vamos lá, o que é o Docker Desktop? O Docker Desktop é uma ferramenta criada pela Docker para fazer com que você consiga executar containers Docker dentro do Windows. É uma ferramenta que torna possível você trabalhar com Docker no ambiente Windows. Lembrando, Docker, containers, são tecnologias que vêm do mundo Linux. E como é que funciona o Docker Desktop por debaixo dos panos? O Docker Desktop precisa ter o WSL instalado na sua máquina Windows. Por quê? Porque ele cria distribuições Linux dentro do WSL para conseguir trabalhar. Então, por debaixo dos panos, o Docker Desktop vai criar uma distro Linux para conseguir trabalhar no ambiente windows o docker desktop ele é interessante para ser utilizado no ambiente windows porque ele torna você ele faz com que você consiga criar containers windows e linux no seu ambiente certo e ele tem alguns ferramentais que são bem interessantes no ambiente Windows, mas ele tem um alto consumo de recursos da sua máquina.

**[01:13]** Você vai ter ali 1 GB de RAM, pelo menos, só para o Docker Desktop. Então, se a sua máquina tem menos recursos, eu não aconselho que você utilize o Docker Desktop. Se você trabalha com tecnologia .NET, trabalha com Visual Studio para criar aplicações utilizando o C Sharp e todo o ambiente Microsoft, aí não tem jeito, porque se você quiser trabalhar com Visual Studio integrado, você vai precisar ter o Docker Desktop. Se você utiliza outras linguagens, dá para utilizar a instalação direto no WSI que a gente vai ver mais na frente, ok? Mas vamos fazer então aqui a instalação do Docker Desktop. Eu vou compartilhar aqui a minha tela. Novamente, eu tenho aqui uma instalação do Windows 11 zerada, atualizado, certo?

**[02:03]** Então, isso é um requisito. Atualize a sua versão aí do windows deixa sempre o update é ativo e instalando as atualizações e aqui no caso eu já tenho o wsl instalado que eu estou já com a distribuição ubuntu habilitada não importa a distribuição que você tenha aí instalada e vai funcionar com todas. Eu aqui no caso tenho Ubuntu, mas você pode utilizar qualquer uma, ok? Então, vamos lá fazer aqui o processo de instalação. Eu vou entrar aqui em docker.com, certo? Para a gente ver aqui a página de instalação, vamos entrar aqui em e aqui ó, download e certo? Um ponto muito importante aqui, o muita gente vai falar assim, ah pô, meu ele é pago e tal, mais ou menos. O ele tem sim uma camada paga que você precisa pagar ali para utilizar o Docker Desktop, caso você tenha ali a sua empresa faturando mais de, se não me engano, 10 milhões de dólares e tenha mais de 250 funcionários.

**[03:20]** Não é o nosso caso aqui, então ele vai sair gratuitamente, você pode instalar sem problema nenhum. Mas se você for utilizar no ambiente da sua empresa, aí você tem que verificar se precisa pagar ou não, certo? Eu vou considerar aqui que você não precisa pagar o que você está rodando na sua empresa já licenciada e tudo certo, beleza? Então vamos lá, eu vou pegar aqui o link de instalação, vai estar aí junto na plataforma, aqui ó, Docker Desktop para Windows, e aqui você vai fazer o download do Docker Desktop. Vou esperar aqui ele terminar o download, está aqui fazendo ainda. Lembrando, novamente, você precisa ter o WSL já instalado na sua máquina, já ter esse ambiente rodando, o Windows subsiste em Linux, porque como eu disse, por debaixo dos panos ele vai utilizar ele, ele vai virtualizar uma distribuição Linux.

**[04:16]** Então, deixa eu terminar aqui o processo. Aqui, mais 53 segundos, 50 e pouco, menos de um minuto. A internet aqui não está ajudando. O sinal aqui está bem fraquinho, mas vamos lá, vamos nessa. Não vai impedir a gente gravar aqui. Deixa ele terminar. Eu vou cortar aqui para o momento em que ele termina o download. Aqui, ó, ele terminou o download. Eu vou abrir aqui agora a pasta. E, cara, instalação padrão download. Aqui, ó, ele terminou o download. Eu vou abrir aqui agora a pasta. E, cara, instalação padrão Windows. Aqui, dois cliques, né? Ele vai abrir aqui o Dock Desktop, instalação. Novamente, vou reforçar. Precisa ter o WSL2 instalado na máquina. Beleza. Tá aqui, vou botar aqui o sim.

**[05:02]** Aí, vai abrir aqui o processo de instalação aí deixa eu terminar aqui de abrir beleza inicializar aqui a instalação aqui ó e pergunta se eu quero utilizar o WSI2 no lugar do Hyper-V sim não utilize o Hyper-V aqui né ele inclusive vai ser descontinuado se você quer adicionar aqui o atalho no desktop no caso aqui não quero do Ok e ele vai fazer aqui todo o processo de instalação para mim o processo demora um pouquinho também vou cortar aqui até o momento que ele termina aqui ó acabou a instalação eu vou fechar aqui e ele vai reiniciar a máquina para mim, né?

**[05:49]** Porque ele faz todo um processo aqui de atualização. Aí tem que reiniciar. Vou esperar aqui terminar também a atualização para a gente começar a utilizar aqui o Docker. Aqui, ó, terminou. Deixa eu logar aqui de novo, certo? E agora a gente vai ter o docker desktop instalado aqui no ambiente. Deixa a máquina inicializar aqui, certo? Se eu abrir aqui no iniciar, aqui provavelmente ele já, a máquina que tá iniciando, tá carregando, vai aparecer aqui, mas se você olhar aqui, opa, vou botar aqui, ó, Docker Desktop, está aqui, ó, já o aplicativo instalado. Eu vou abrir aqui, deixa ele carregar, aqui já está inicializando, olha lá, ele inicia o Dockercker engine e se eu vir aqui enquanto isso deixa eu abrir aqui o terminal na e se eu abrir aqui o terminal e executar agora aqui o wsl list botar aqui menos v para ele está as distribuições Linux que eu tenho aqui na minha máquina, ele ainda não adicionou aqui, porque ele está inicializando o Docker Engine ainda.

**[07:09]** Aqui eu vou aceitar o termo, vou fechar aqui. Aí está começando aqui, está inicializando, depois eu autentico aqui, fecho, beleza. Ele ainda está inicializando, mas quando ele terminar aqui a inicialização, a gente vai ver aqui duas distribuições Linux também a mais aqui no WSL. Por isso que o Docker Desktop consome mais recursos do seu sistema operacional. Ele cria mais recursos dentro do Windows por conta dessa virtualização que ele precisa do Linux. Aqui ele está inicializando ainda, está aqui começando também. Deixa ele terminar aqui.

**[07:55]** Ele terminou e demora um pouquinho nessa inicialização inicial. E agora se eu executar aqui o WSI Lix, você vê que eu tenho aqui duas distribuições também. Isso é necessário para poder trabalhar com o Docker. Mas se eu rodar aqui, Docker, ele já tem aqui o Docker instalado. Eu já posso utilizar o Docker tranquilamente. E na parte de configuração aqui do docker-desktop é importante verificar aqui dois pontos vir aqui na parte de settings docker engine não desculpa aqui em resource certo e verificar aqui ó integração do WSL se você quiser trabalhar com o do no seu WSL, na sua distribuição Linux, rodando aqui no WSL, aqui no caso no Ubuntu, você tem que habilitar esse cara aqui. No caso, eu habilitei no meu default distro, no caso aqui é o Ubuntu, ou poderia marcar aqui, mas é importante isso aqui estar marcado, senão ele não vai funcionar. Se eu vir aqui agora, ele vai funcionar porque isso aqui tá marcado na minha distro default.

**[09:12]** Se eu aplicar aqui, ele vai reiniciar o Docker e se eu executar aqui agora, olha lá, ele não funciona porque eu desabilitei. Então, é importante se você vai trabalhar integrado com WSL isso aqui tá habilitado aí vai aparecer aqui todas as distribuições que você tiver vai estar aqui você vai marcar beleza é muito importante isso você for trabalhar com o seu WSL eu viro fazer aqui agora ele tá provavelmente aplicando ainda mas ela já foi e funciona ok bom legal então essa aqui é a instalação do docker utilizando o docker desktop no windows

---

← [As opções para usar Docker no Windows](../m02-instalacao-do-docker/dp05-m02-a03-as-opcoes-para-usar-docker-no-windows.md) · [Docker no Windows - Rancher Desktop](../m02-instalacao-do-docker/dp05-m02-a05-docker-no-windows-rancher-desktop.md) →
