---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Instalação"
aula: 4
titulo: "Instalando istio ctl"
duracao: "08:29"
status: transcrita
conteudo_id: 7046
video_id: "c9e9af5a-69c2-4197-af45-9eb67f4bf962"
temas: []
---

# Instalando istio ctl

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Instalação](f306-m03-instalacao.md)

← [Criando cluster](../m03-instalacao/f306-m03-a03-criando-cluster.md) · [Instalando istio no cluster](../m03-instalacao/f306-m03-a05-instalando-istio-no-cluster.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai fazer o nosso processo de instalação do Istio. O Istio é uma ferramenta extremamente poderosa e quando a gente faz o processo de instalação você tem que entender que nós temos alguns conceitos importantes que você tem que internalizar, principalmente em relação aos perfis que o Istio trabalha. Você vai perceber que quando a gente quer instalar o Istio, a gente escolhe quais são os principais métodos, entre aspas, que ele tem. Atualmente ele é muito mais enxuto e depois você trabalha com algo que a gente chama de add-ons para fazer a instalação, mas antigamente era um pouco diferente, já tinha muita coisa em alguns profiles dele e eu quero fazer uma navegação básica aqui com você para a gente conseguir trabalhar melhor com ele.

**[00:51]** Vamos lá. Se você olhar aqui, este é o site do Istio, istio.io. E uma coisa bem interessante é que de uma forma geral, ele tem uma documentação legal, não é a melhor documentação do mundo, mas de uma forma ou de outra, praticamente quase todos os exemplos que você quer utilizar de funcionalidade, ele tem ali para você dar uma sapeada. Agora um dos pontos importantes é o processo de instalação, que você tem que entender de uma forma bacana aqui. Ao entrar no site do Istio, neste momento ele está na versão 1.9, mas no momento que você está assistindo este vídeo, talvez ele possa já ter evoluído.

**[01:40]** Um grande ponto que você tem que entender é que nesta primeira coluna aqui no site tem Get Started, e quando você acessa esse Get Started, eu vou aumentar agora o zoom aqui para ficar um pouco melhor para a gente conseguir enxergar. Deixa eu deixar ele bem grande mesmo, não tem problema. Ele tem um passo a passo de como você faz a instalação, e um ponto importante, e isso aí poucas pessoas acabam se ligando. O Istio não foi feito especificamente para o Kubernetes, ele funciona em outras plataformas, mas obviamente o Kubernetes possui os manifestos para a gente conseguir fazer a aplicação. Então o que o Istio tem? O Istio tem uma espécie de tradução para os manifestos Kubernetes. No final das contas, quando você vai instalar o Istio, você vai estar apenas dando um Kubectl Apply ali num monte de manifestos que vai fazer a instalação do Istio. Agora, para facilitar a vida e você não ter que ficar gerando e indo atrás destes manifestos, o Istio tem algo extremamente importante, que é bem legal, que é um client do Istio. No Kubernetes, a gente tem o Kubectl, que a gente está cansado de utilizar, e o Istio tem o Istioctl. O Istioctl vai nos ajudar principalmente a fazer o processo de instalação. Como que você instala o bendito Istioctl aqui? Aqui no site do Istio, de uma forma geral, ele já tem o processo de instalação. Você vai baixar esse cara aqui, vai fazer a instalação, vai baixar esse cara, e na hora que você vai baixar, você vai descompactar esse cara aqui na sua

**[03:25]** pasta. Eu vou fazer isso aqui para ficar mais transparente possível aqui para você. Sempre partindo que você está rodando com Mac ou com Linux ou com WSL. Então vamos lá, eu vou voltar aqui no meu terminal e vou colocar o seguinte, deixa eu criar uma pastinha aqui, bom não tem problema, vai assim mesmo. Então vou dar um colar aqui, ele vai baixar aqui para mim, show de bola, e agora ele já dá o nosso próximo passo que a gente tem que fazer no final das contas. Próximo passo aqui é que ele tem uma pasta chamada Istio-1.9.4, essa é a versão atual do Istioctl na hora que eu estou instalando aqui na nossa máquina.

**[04:17]** Então se eu entrar aqui, Istio-1.9.4, você vai ver aqui que eu tenho os arquivos bonitões do Istio para eu conseguir trabalhar. A pasta que eu estou mais interessado aqui é a pasta bin, aonde de fato a gente tem o Istioctl. Então se eu colocar aqui bin Istioctl, ele vai rodar aqui para mim o Istioctl. Wesley, o que eu faço com essa pasta? Você vai mover essa pasta para onde você quiser no seu computador. Você pode deixar na raiz do seu usuário do jeito que está agora, não tem problema. Eu normalmente costumo mover para a pasta opt, e normalmente essa pasta opt você tem que rodar com o sudo. Mas partindo do princípio que você vai deixar aqui na pasta da raiz do seu usuário, então nesse meu caso ele está na pasta home do meu Wesley, e Istio-1.9.4, o que você vai ter que fazer? Você vai ter que configurar isso aqui, a pasta bin, como na variável pass de ambiente. O porquê que a gente faz isso no final das contas? Para que quando nós digitarmos Istioctl em qualquer lugar do nosso computador, a gente consiga rodar. Então a variável pass aqui tem que poder ser acessado onde ela guarda as variáveis de ambiente. Eu tenho todas as minhas variáveis de ambiente, tenho aqui uso cargo do Rust, tenho Istio aqui na minha pasta opt Istio-1.9.4, tenho o Golang rodando aqui, então é o Google, tenho o da Amazon,

**[06:00]** tenho um monte de variável de ambiente rodando aqui no meu computador. Então o que você vai fazer? Você vai mover essa pasta para onde você quiser no seu computador, ou pode deixar até na sua pasta home, e daí se você tiver usando o Zshell ou o Bash, você vai colocar o endereço desse cara aqui. Como que você pode fazer? Você pode dar um Vim, ou abrir com o editor do que você quiser, e você pode colocar ZSH, RC, e aqui embaixo tem todas as suas variáveis de ambiente. Você pode ir lá no finalzão dela. Como que eu faço para ir no final usando o Vim? Se dá um shift G, ele vai para o final do arquivo, e você vai ver aqui que eu mesmo configurei e dei um export path, concatenando o path com barra opt barra Istio-1.9.4 barra Vim. Legal? Você fazendo isso, você está feliz, porque você já configurou a sua variável de ambiente para você trabalhar. Wesley, como é que eu saio do Vim? Você dá um ESC, dois pontos, WQ, ele vai salvar e vai sair aqui para você. Wesley, estou digitando Istio-CTL e não está funcionando. É porque ou você tem que iniciar uma nova sessão do seu terminal, abre uma nova aba, ou você vai fazer o seguinte, você vai dar um comando chamado source.zshrc e ele vai executar aquele comando e agora você já vai poder rodar um Istio-CTL normalmente aí na sua máquina. Legal? Então, essas aqui são as recomendações mais básicas

**[07:43]** para você fazer esse processo do Istio-CTL. Isso que eu acabei de fazer, pessoal, de forma geral é bem básico, que é basicamente instalar um programa e configurar uma variável de ambiente a path para ele funcionar. Mas eu resolvi fazer aqui, vamos dizer, assim mesmo, somente para garantir que ninguém iria ficar para trás. De qualquer forma, eu espero que você consiga, faça a instalação e a nossa ideia é que você tenha esse resultado final aqui assim que você terminar. Maravilha? Então, no próximo vídeo, a gente já vai iniciar a instalação do Istio no nosso cluster. Legal? Até agora a gente só instalou o Istio-CTL, agora a gente vai querer instalar o Istio no nosso cluster Kubernetes. Então, vamos lá!

---

← [Criando cluster](../m03-instalacao/f306-m03-a03-criando-cluster.md) · [Instalando istio no cluster](../m03-instalacao/f306-m03-a05-instalando-istio-no-cluster.md) →
