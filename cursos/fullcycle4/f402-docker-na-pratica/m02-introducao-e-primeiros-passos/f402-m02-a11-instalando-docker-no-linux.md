---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Introdução e primeiros passos"
aula: 11
titulo: "Instalando Docker no Linux"
duracao: "09:04"
status: transcrita
conteudo_id: 14763
video_id: "4e62165c-d5fb-47f5-b07a-93346fe067b3"
temas: []
---

# Instalando Docker no Linux

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Introdução e primeiros passos](f402-m02-introducao-e-primeiros-passos.md)

← [Tutorial Docker e WSL2](../m02-introducao-e-primeiros-passos/f402-m02-a10-tutorial-docker-e-wsl2.md) · [Link - Instalando Docker no Linux](../m02-introducao-e-primeiros-passos/f402-m02-a12-link-instalando-docker-no-linux.md) →

## Transcrição revisada pela plataforma

Vamos falar sobre a instalação do Docker no Linux. Há alguns pontos importantes que quero destacar. O primeiro ponto é que você pode instalar o Docker no Linux utilizando tanto o Community Edition (Docker Engine) quanto o Docker Desktop. Inicialmente, vou mostrar como instalar o Docker Engine, que é a versão mais comum entre os usuários de Linux, já que o Linux é o sistema operacional padrão do Docker. Dessa forma, você não precisa necessariamente do Docker Desktop. Esse é o principal ponto que deve ser considerado neste momento.

Para instalar o Docker Engine no Ubuntu, acesse a documentação oficial em docs.docker.com/engine/install/ubuntu. Usarei o Ubuntu como exemplo, mas você pode escolher a distribuição Linux correspondente ao seu sistema. Não há complexidade no processo; na verdade, é bastante simples.

Basicamente, será necessário adicionar o repositório do Docker ao APT do seu sistema. Após isso, atualize os pacotes. Esse é um processo tão simples que, em certas situações, nem valeria um vídeo, mas decidi gravar para aproveitar e discutir sobre o Docker Desktop no Linux.

Assim que o repositório estiver configurado, basta rodar o comando sudo apt-get install docker para instalar o Docker. Ao executar docker version, você verá a versão do Docker Engine Community em funcionamento. Para verificar, você pode rodar o comando sudo docker run hello-world, e o Docker já estará executando o primeiro container no seu sistema. De forma geral, instalar o Docker no Linux é extremamente simples devido ao alto nível de maturidade da plataforma.

No entanto, surge a questão: vale a pena instalar o Docker Desktop no Linux? A documentação oficial menciona que há uma opção de instalação usando o Docker Desktop for Linux. Aqui, é importante analisar os prós e contras dessa abordagem. O Docker Desktop para Linux utiliza uma máquina virtual, o que pode parecer estranho, já que o Docker não necessita de uma máquina virtual para funcionar no Linux. Isso nos leva à questão: por que utilizar uma máquina virtual?

A principal razão é que o Docker Desktop oferece um ambiente de desenvolvimento isolado no computador, evitando que esse ambiente interfira no sistema operacional. Quando você executa o Docker diretamente no Linux, ele roda com privilégios de superusuário, o que pode causar conflitos, como a necessidade de instalar pacotes diretamente no sistema. Com a máquina virtual, você mantém um ambiente isolado e mais seguro para o desenvolvimento.

Por outro lado, esse isolamento tem um custo: o consumo de recursos computacionais. Se o seu computador tiver capacidade suficiente, recomendo fortemente a instalação do Docker Desktop no Linux. Isso porque ele não serve apenas para rodar o Docker, mas oferece benefícios adicionais que complementam o ambiente de desenvolvimento.

O Docker Desktop não é apenas uma ferramenta para rodar o Docker; ele oferece todo um gerenciamento integrado. Com ele, é possível gerenciar containers, visualizar e verificar a segurança das imagens, gerenciar volumes, acessar logs e trabalhar de forma mais eficiente com o terminal. São muitos recursos disponíveis. No curso, inclusive, temos capítulos específicos dedicados ao Docker Desktop, então vale a pena testar.

Para quem utiliza Linux, é importante saber que tudo o que será apresentado, exceto os recursos específicos do Docker Desktop, pode ser acompanhado utilizando o Docker Engine. No entanto, alguns pontos devem ser observados ao usar o Docker Desktop. Por ele exigir uma máquina virtual, será necessário configurar o KVM para habilitar a virtualização e permitir a execução da máquina virtual.

O KVM requer, no mínimo, 4 GB de RAM. Na documentação oficial, há um passo a passo para configurar o KVM. Apesar de não fazer a configuração diretamente aqui, recomendo que você teste o Docker Desktop e veja se ele atende às suas necessidades. Para configurar o KVM, é necessário usar o comando modprobe kvm. Dependendo da sua plataforma, ajustes adicionais podem ser necessários. Por exemplo, em sistemas ARM, será preciso configurar o KVM ARM, ao invés de _amd ou _Intel. Depois de confirmar que o KVM está funcionando, é preciso garantir que os drivers estejam instalados e que as permissões para o usuário estejam corretamente configuradas.

Para instalar o Docker Desktop no Ubuntu, será necessário baixar um arquivo .deb correspondente ao seu sistema operacional. Por padrão, o pacote é gerado para a arquitetura AMD64. Se você estiver utilizando uma máquina ARM, será necessário modificar o link de download, substituindo "AMD64" por "ARM64". Após o download, basta entrar na pasta do arquivo e usar o comando apt-get install para realizar a instalação.

Depois de instalado, o Docker Desktop estará disponível na pasta de aplicações do sistema. Você pode executá-lo diretamente ou configurar sua inicialização automática com o systemctl. Assim, ele será iniciado automaticamente ao ligar o computador.

Agora, uma recomendação: se o seu computador não tiver recursos suficientes, como memória e processamento, talvez seja melhor não instalar o Docker Desktop, pois a máquina virtual pode consumir muitos recursos. Nesse caso, o Docker Engine pode ser uma solução mais leve e eficiente. No entanto, é importante lembrar que optar pelo Docker Engine significa abrir mão de alguns recursos avançados que o Docker Desktop oferece.

No final, cabe a você decidir qual opção atende melhor às suas necessidades. Teste as opções e veja qual é a mais adequada. Essa foi a explicação sobre a instalação do Docker no Linux. Vamos continuar com o curso.

## Transcrição

**[00:00]** Bom, pessoal, agora a gente vai falar aqui da instalação do Docker no Linux, tá? Então, tem alguns pontos que eu quero falar aqui com você. Primeiro ponto é o seguinte, você pode instalar o Docker no Linux, tanto usando o Community Edition, o Docker Engine, quanto na versão Docker Desktop, tá? Primeiramente, eu vou mostrar aqui pra vocês como é que a gente instala esse cara aqui no seu Linux, tá? Usando o Docker Engine, que é o mais comum com a galera que usa Linux, porque como o Linux é o sistema padrão do Docker, então você não precisa necessariamente do Docker Desktop, tá?

**[00:50]** Então, esse aí é o grande ponto que você tem que ter em mente nesse momento, tá? Então, você não precisa do Docker Desktop obrigatoriamente. Mas depois a gente vai fazer uma discussão sobre isso aqui. Como é que eu instalo o Docker Engine no Ubuntu, tá? Se você entrar em docs.docker.com.enginera engine, barra install, barra Ubuntu, ele vai trazer aqui, né? Eu vou usar o Ubuntu como exemplo, mas você pode escolher o seu sistema operacional, a sua distribuição do Linux aqui. Assim, não tem muito segredo, tá? Não tem segredo nenhum no final das contas, tá? Basicamente, o que você vai precisar, né? Nesse caso, é colocar aqui o repositório do Docker dentro do seu APT, tá? Então eu vou colar aqui. E ele vai dar um update. É muito simples de... Assim, é um passo a passo muito simples, dependendo da situação, ele nem valeria um vídeo, mas eu quis mais gravar esse vídeo aqui para vocês, para fazer discussão sobre o Docker Desktop aqui no Linux, tá?

**[01:49]** Então é o seguinte, copiei a linha aqui para ele dar um apt, eu já tenho esse cara instalado aqui no meu computador, então ele já vai falar que está instalado, mas basicamente, você colocou, registrou no repositório, deu um apt-get install, docker já vai estar instalado, você digitar aqui um docker version aqui, tá? Você já vai ver aqui que tá rolando, né, o docker engine community, tá? Então, é basicamente isso, né, sudo docker run hello world, a gente vai ter já o Docker rodando o nosso primeiro container aqui no nosso computador, tá? Então, assim, Linux não tem muito segredo, tá? Um nível de maturidade tão grande do Docker que a coisa mais simples que tem é instalar o Docker no Linux, de forma geral, tá?

**[02:39]** Agora, tá? Vale a pena instalar o Docker Desktop no Linux? Por que eu estou dizendo isso? O Docker Desktop, se você olhar aqui na própria documentação, ele fala que eu tenho alguns formatos de instalação. E um formato é instalar usando o Docker Desktop for Linux. E você deve estar pensando, vale a pena eu instalar esse cara? Porque a primeira observação aqui que ele faz é o seguinte, olha, o Docker Desktop para Linux usa uma virtual machine. E daí se você olhar, você fala, poxa, o Docker precisa de uma máquina virtual para rodar no Linux? Não, não precisa. Por que eu vou criar uma máquina virtual? E aí que entra a grande discussão se vale a pena a gente fazer isso ou não. A grande sacada da Docker ter uma máquina virtual pro Docker Desktop é que você tem realmente o ambiente isolado do Docker pra desenvolvimento no seu computador sem com que esse ambiente afete o seu sistema operacional.

**[03:36]** Porque uma vez que você tá rodando o Docker no seu computador de forma geral, você tá rodando por padrão com super usuário, né? Isso pode, de alguma forma, atrapalhar, você ter que ficar instalando alguns pacotes ou qualquer coisa direto no seu sistema operacional, sendo que você pode ter uma máquina virtual com ambiente muito mais isolado. Mas é óbvio, tudo tem um preço. A grande vantagem de ter uma máquina virtual dentro do próprio Linux é você ter esse isolamento. É muito mais seguro e tudo mais. Por outro lado de ter uma máquina virtual dentro do próprio Linux é você ter esse isolamento, né? É muito mais seguro e tudo mais. Por outro lado, é uma máquina virtual e vai consumir recurso computacional. Seguinte, se você tem recurso computacional suficiente no seu computador, eu super recomendo que você instale o Docker Desktop no Linux, por um motivo muito claro, porque o Docker Desktop não é apenas algo para rodar o Docker.

**[04:29]** Ele tem todo um gerenciamento do Docker no Docker Desktop, ele não é apenas algo para rodar o Docker. Ele tem todo um gerenciamento do Docker no Docker Desktop. Então, eu gerencio os meus containers, vejo imagens, vejo segurança de imagens, gerencio os meus volumes, consigo trabalhar com o terminal muito mais rápido, vendo os logs. Então, assim, é muito recurso. A gente tem, inclusive, no curso, módulos específicos só para... Capítulos só só pra Docker Desktop. Então vale a pena você testar, tá? Mas você que é usuário Linux, saiba que tudo que a gente vai mostrar aqui, né, tirando recursos do Docker Desktop, você vai conseguir acompanhar com o Docker Engine, tá? Agora, tem alguns pontos aqui que são importantes você se ligar, tá? Como ele fala que ele vai precisar você rodar, né, uma máquina virtual aqui, então você vai precisar, de uma forma ou de outra, tá, ter o KVM.

**[05:17]** O KVM é o cara, né, pra você habilitar a virtualização, né, pra ele poder fazer emulação, né? Pra rodar a nossa máquina virtual. Então, ele traz alguns requisitos aqui, que você precisa de pelo menos 4 gigas de RAM pra conseguir rodar esse cara, e aí tem o passo a passo de você fazer a instalação do KVM. Eu nem vou fazer isso aqui no meu computador, você decide se você quer instalar o Docker Desktop ou não. Eu acho que valeria a pena você pelo menos testar, tá? Mas o primeiro ponto é, você não pode esquecer de configurar o KVM, né, pra rodar sua máquina virtual, então você dá um mode probe aqui no KVM e depois você escolhe o... aqui a sua plataforma.

**[06:04]** Se você estiver usando ARM, provavelmente você vai ter que ter alguns passos a mais aqui, mas de forma geral é download probe, e se for para ARM, você vai dar um KVM ARM, ao invés de AMD ou ao invés de underline IT. Então, quando você dá um KVM OK, você vai garantir que esse cara tá rodando aqui pra você e que tá instalado os drivers, setar a permissão pro seu usuário e seguir aí pra frente, tá? Na hora de você seguir pra fazer a instalação do Docker, por exemplo, aqui no Ubuntu, o que que vai acontecer, tá, pra fazer essa instalação do Docker Desktop? Ele vai pedir pra você baixar, baixar um arquivo .deb, um arquivo do Ubuntu, ou de acordo com o seu sistema operacional.

**[06:53]** Então, você vai clicar aqui, debpackage, para você fazer a instalação. Dica importante, por padrão, esse debpackage, ele roda para AMD64. Se você clicar aqui e tiver uma máquina ARM, ele não vai funcionar. Então o que você vai ter que fazer? Se você olhar aqui na minha barra de endereço, quando eu coloco o mouse aqui, ali embaixo está aparecendo o link para download, está vendo? E está ali, Linux barra main, barra AMD64, Docker Desktop, AMD64 e AMD64.deb. Se você olhar aqui bem na minha barra de status aqui do meu navegador, aparece aqui embaixo. E o que acontece? Você vai substituir o que tem AMD64 para ARM64, você vai entrar na pasta onde você baixou esse arquivo e vai dar um apt-get install e ele vai instalar o Docker Desktop para você.

**[07:49]** E uma vez esse cara sendo instalado, você vai ver ele na sua pasta de aplicações aqui no seu sistema operacional, você vai clicar e vai fazer execução desse cara. Ele também fala, se você quiser, você pode inicializar aqui o Docker Desktop com o Systemctl, então ele já vai ser iniciado ali no seu computador, e aí você já vai ter a utilização do seu Docker Desktop também aí no seu Linux, tá? E aí você decide se você vai fazer essa instalação ou não. Recomendo você fazer um teste, tá? Se você está no seu Linux, tá? E aí você decide se você vai fazer essa instalação ou não. Recomendo você fazer um teste, tá? Se você está usando o Linux. Apesar que 98% das pessoas que eu já falei usam sempre o Docker Engine, é mais fácil, é mais leve.

**[08:36]** E assim, né? Máquina virtual tem um peso. E se você não tem uma máquina muito boa, eu recomendo que você nem instale o Docker Desktop, mas você vai perder os recursos que o Docker Desktop traz. Então, é uma balança, você tem que ver o que você quer, vale a pena você dar uma testada aí. Mas basicamente é isso, pessoal. Fazer a instalação aí no Linux do Docker, fechou? Então, vamos seguir aí para o nosso curso.

---

← [Tutorial Docker e WSL2](../m02-introducao-e-primeiros-passos/f402-m02-a10-tutorial-docker-e-wsl2.md) · [Link - Instalando Docker no Linux](../m02-introducao-e-primeiros-passos/f402-m02-a12-link-instalando-docker-no-linux.md) →
