---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Iniciando com Kubernetes"
aula: 2
titulo: "Instalando Kind"
duracao: "09:44"
status: transcrita
conteudo_id: 6843
video_id: "18b44ff3-7115-40ea-8b5b-4ba2165eccd6"
temas: []
---

# Instalando Kind

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Iniciando com Kubernetes](f305-m02-iniciando-com-kubernetes.md)

← [Introdução ao Kubernetes](../m02-iniciando-com-kubernetes/f305-m02-a01-introducao-ao-kubernetes.md) · [Dica start Kind](../m02-iniciando-com-kubernetes/f305-m02-a03-dica-start-kind.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai começar a colocar a mão na massa, é isso mesmo. Mas a primeira coisa que você tem que entender é que tudo que a gente vai fazer agora, a partir de agora, vai ser local. Então a minha ideia aqui é que você não gaste seus créditos em um cloud provider nesse momento para você aprender a trabalhar com o Kubernetes. Na realidade, a minha ideia é muito pelo contrário. Eu quero que você entenda bem de Kubernetes sem gastar nenhum centavo e é por conta disso que nós vamos rodar o Kubernetes localmente. Existem diversas ferramentas para você fazer isso. Tem uma ferramenta que é muito conhecida, que ela é chamada de Minikube. A ideia do Minikube é que você cria uma máquina virtual e nessa máquina virtual acaba instalando o Kubernetes. Existem também formas de você usar o drive do Docker e tudo mais, mas atualmente, pelo menos no momento que eu estou gravando esse vídeo, eu gosto muito de utilizar uma ferramenta. Essa ferramenta é chamada de Kind. Essa ferramenta, o que ela faz no final das contas? Ela instala o Kubernetes na sua máquina, mas ela instala o Kubernetes rodando containers Docker. Então, você não precisa de máquina virtual, você não precisa de nada disso. Você rodando o Kind, a cada container vai ser como se fosse um node de Kubernetes para você conseguir trabalhar. Então, daqui pra frente, eu recomendo que você trabalhe com o Kind. Uma outra coisa

**[01:42]** muito bacana do Kind é que ele possibilita que você configure diversos nodes do Kubernetes para você ter uma noção um pouco mais realista de como o Kubernetes funciona. Então, vamos lá que eu quero mostrar o Kind aqui pra vocês e depois que a gente fizer isso e ele estiver instalado, eu quero configurar o Kind pra gente dar uma brincada no terminal e criar o nosso cluster. Maravilha? Então, vamos lá. Pessoal, seguinte, eu estou aqui com o site do Kind aberto. Este endereço aqui, o kind.six.k8s.io ele é um processo totalmente, é um projeto totalmente bacana realmente de como você consegue trabalhar. Como que você instala esse bichinho? Vamos lá. Uma forma de você instalar esse bichinho, se você estiver trabalhando com o Golang, é você pode dar um golget no Kind e daí, simplesmente, ele vai instalar o Kind e você consegue trabalhar. Outras opções aqui que você tem no processo de instalação do Kind, basicamente, é seguir esses processos aqui. Deixa eu mostrar aqui pra você. Você pode instalar o Kind usando esse User Guide. Vamos aqui, esse aqui que eu estava procurando. Então, vamos lá.

**[03:13]** Installation. Primeira coisa que você tem que pensar. Quando a gente vai utilizar o Kubernetes, nós precisamos ter uma ferramenta, um camarada que ele chama de kubectl. Você vai enjoar de ouvir falar nesse cara aqui. Esse kubectl, basicamente, ele é o client do Kubernetes que vai se comunicar com o servidor do Kubernetes. Então, por conta disso, você tem que instalar esse kubectl. Então, o grande ponto aqui é que quando você instala o Kind, você não precisa ter o kubectl, especificamente falando. Agora, o grande ponto é que se você não tiver o kubectl e instalar o Kind, o seu cluster vai estar rodando, mas você não vai ser capaz de se comunicar com o seu cluster, porque você não tem esse kubectl. Então, a dica que eu dou aqui pra você é o seguinte.

**[04:29]** Instale o kubectl. Aqui, inclusive, ele já deixa o link pra você aqui, kubectl installation docs. Você vai clicar nesse camarada aqui e você vai simplesmente seguir o processo de download, de instalação. Então, você consegue baixar o binário aqui usando o Linux, ele mostra todo o processo que você pode fazer. Se você estiver utilizando o Mac, eu recomendo que você use, utilizando aqui o Homebrew. É assim que eu instalo no meu macOS. Você pode fazer o download também e baixar. E, pra você instalar esse camarada no Windows, basicamente você vai baixar esse camarada aqui e você vai perceber que é um executável. E, como ele é um executável, a única coisa que você tem que fazer é adicionar esse executável em alguma pasta que esteja configurado o path do seu Windows.

**[05:38]** Então, quando você fizer isso em qualquer local do seu computador, que você estiver utilizando, você digitar ali kubectl, como está dentro do path, ele vai ser ali reconhecido esse comando. Então, essa aqui é a minha principal dica aqui pra você, independente do sistema operacional. Mas, nesse caso, principalmente se estiver utilizando o Windows, bota o kubectl dentro de alguma pasta ou cria uma pasta e adiciona essa pasta no seu path do Windows. Então, essa aqui é uma forma de você conseguir instalar. Uma outra parada que é muito bacana e muita gente gosta mesmo de utilizar pra trabalhar com Windows, é utilizar esse chocolate. O que esse camarada faz? Ele é como se fosse um package manager pra Windows e, basicamente, você instala o kubectl e já vai estar tudo instalado aqui. Então, já dá pra você perceber que existem diversas maneiras de você botar pra rodar o kubectl. De uma forma ou de outra, você vai perceber que, no final das contas, é sempre um arquivo executável, independente do sistema operacional. Você vai ter um .exe pro Windows, você vai ter um arquivo executável gerado pro Linux e outro tipo arquivo executável pro Mac.

**[07:05]** Basta você baixar, botar na sua pasta path ou você utiliza um gerenciador de pacotes. Tanto pro Windows quanto pro Mac e pronto pro Linux, você vai ter isso em todos os ambientes. Então, essa aqui é a primeira coisa que você tem que fazer pra você utilizar o Kubernetes, ter o kubectl instalado. Uma vez que você tem o kubectl instalado, você aqui vai ter a opção de instalar o kind no Mac. Então, você vai dar um brew install kind, então se você tiver utilizando o Mac, ele vai instalar bonitinho aqui pra você. No Linux, ele dá exatamente o que você precisa fazer também.

**[07:51]** Você vai baixar esse camarada, simplesmente vai ter o kind, um arquivinho também executável, bota no path e simplesmente você vai conseguir rodar. E no Windows, mesma coisa aqui. Vai baixar o executável, vai botar em alguma variável de ambiente. Novamente, se você estiver usando o Windows, recomendo você usar esse choco install aqui, que ele faz esse processo todo automaticamente aí pra você. Então, galera, essa é a dica inicial que eu queria dar pra você, somente pra você entender. O kind, ele cria o seu cluster, mas pra você gerenciar o seu cluster, você precisa do kubectl e aí é por conta disso que você tem que instalar esses dois carinhas.

**[08:43]** Uma dica que eu vou dar aqui pra você, principalmente se você está utilizando o Windows. Se você está utilizando o Windows, eu super recomendo que você trabalhe com o WSL2, ou seja, o Windows, você consegue usar o Linux basicamente dentro do Windows e aí você vai ter o Docker dentro desse Linux e você dentro desse Linux está no Windows, o que você vai fazer, você também vai poder utilizar o kind. Então, recomendo você sempre utilizar o WSL2 quando nós estivermos falando aí de Windows. Maravilha? Galera, no próximo vídeo a gente vai criar o nosso primeiro cluster Kubernetes utilizando o kind.

**[09:34]** Então, bora aí, instala toda essa parada e eu te vejo aí no nosso próximo vídeo.

---

← [Introdução ao Kubernetes](../m02-iniciando-com-kubernetes/f305-m02-a01-introducao-ao-kubernetes.md) · [Dica start Kind](../m02-iniciando-com-kubernetes/f305-m02-a03-dica-start-kind.md) →
