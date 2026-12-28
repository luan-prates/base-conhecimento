---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Instalação"
aula: 2
titulo: "Instalando k3d"
duracao: "05:20"
status: transcrita
conteudo_id: 7044
video_id: "5e9043b0-f1ae-43d0-b935-2d38890151b3"
temas: []
---

# Instalando k3d

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Instalação](f306-m03-instalacao.md)

← [Sobre o processo de instalação](../m03-instalacao/f306-m03-a01-sobre-o-processo-de-instalacao.md) · [Criando cluster](../m03-instalacao/f306-m03-a03-criando-cluster.md) →

## Transcrição

**[00:00]** Bom pessoal, conforme eu falei aí pra vocês no vídeo anterior, agora chegou a hora de a gente instalar, eu vou mostrar na realidade aqui pra vocês, esse famoso aí K3D e como que esse cara, ele vai te ajudar no seu dia a dia, principalmente, inclusive, quando você quiser rodar o Kubernetes na sua máquina. Lembrando galera, nós temos diversas outras opções pra você brincar com Kubernetes na sua máquina, você tem o Minikube, você tem o Kind, você tem o K3D, você tem o Micro K8S, então tem bastante opções aí nesse caso. Nessa opção, pra gente trabalhar com isso, na minha opinião, o K3D, ele é uma ótima opção, então vamos falar sobre esse cara, deixa eu mostrar o site desse camarada aqui pra você, vamos lá.

**[00:50]** Seguinte meu povo, esse aqui é o site do K3D, então k3d.io, aqui você já vai conseguir ter uma ideia de como é que funciona esse cara aqui, ele está falando inclusive que essa página está trabalhando em cima da versão 4, um ponto importante aqui pra falar com vocês é que no momento dessa gravação está na versão 4, mas de forma geral, as mudanças que podem ter de uma versão pra outra, raramente são abruptas que vão atrapalhar aí no seu processo de trabalho. Aqui mesmo, ele fala, deixa eu inclusive aumentar o zoom aqui pra você, porque fica melhor, ele até fala aqui pra gente, olha só, o K3D é um wrapper, lightweight wrapper, é um wrapper super leve pra rodar o K3S, o K3S é uma versão minimalista, é uma distribuição minimalista do Kubernetes pra rodar ali dentro do Docker, então isso aqui facilita muito a nossa vida, o K3D possibilita também que a gente crie diversos nodes quando a gente vai trabalhar, tudo isso simulando dentro do Docker pra gente brincar com esse cara.

**[02:03]** Wesley, como é que eu faço a instalação do K3D? Se você for aqui em installation, você vai ter diversas opções pra você rodar esse K3D. Uma opção que normalmente o pessoal utiliza bastante é dando um wget, você vai baixar esse arquivo de instalação, vai botar pra rodar e vai funcionar. Lembrando pessoal, eu peço encarecidamente nesse momento pra você, utilize Linux ou Windows com WSL, se você não estiver rodando com Windows WSL, você sempre vai perder performance, você sempre vai encontrar problemas que apenas o Docker Desktop pra Windows, sem trabalhar com WSL, vai trazer esses níveis de problema.

**[02:51]** Então super recomendo aí pra você, é quase como um requirement, como se fosse uma prescrição aí pra você. Um outro ponto aqui super importante é, se você está trabalhando com Mac, acredite que você já deva estar acostumado a trabalhar ali com o Homebrew, o Homebrew ele vai fazer instalação ali no Mac, então não vai ter problema algum. Somente pra você saber, eu já tenho esse cara aqui instalado na minha máquina, então deixa eu colocar aqui pra você dar uma olhada. Quando eu coloco aqui K3D, você vai ver, opa, é K3D né, não é KD3. Olha só, a gente tem já as opções pra gente começar a fazer os processos aqui de instalação, a parte de configuração, a parte de imagens etc, você consegue trabalhar com registros privados etc, então tem bastante coisa aqui pra gente conseguir fazer.

**[03:48]** Mas eu acho que o principal ponto mesmo, que é onde você vai passar o maior tempo pra você conseguir fazer esse processo, é na parte da instalação. Ah Wesley, quero trabalhar só com Windows etc. Normalmente a galera gosta de utilizar esse camarada, o Chocolate, eu não sei nem como pronunciar esse cara, Chocolate, eu não sei como é que fala esse cara aqui, é um package manager pra Windows, então você tem essa opção, mas eu super recomendo mesmo, rode em cima do WSL2, pelo menos no momento que eu estou gravando é 2, mas qualquer coisa em cima do WSL é melhor do que você rodar no Windows puro ali pra você, beleza?

**[04:35]** Então o seu objetivo agora é entrar nesse site, fazer a instalação, chegar ali no seu terminal, rodar aqui K3D e ter esse efeito. E depois disso eu vou mostrar pra você qual vai ser a configuração que nós vamos fazer aí no final das contas, para que nós possamos, de uma forma ou de outra, conseguir trabalhar de uma forma decente com o Kubernetes, mas também que facilite a nossa vida quando a gente quiser acessar de fora, ou seja, do nosso computador, o Kubernetes, utilizando alguns endpoints aí que a gente vai gerar com isso. Maravilha? Então esse aí é o nosso grande ponto, até o nosso próximo vídeo.

---

← [Sobre o processo de instalação](../m03-instalacao/f306-m03-a01-sobre-o-processo-de-instalacao.md) · [Criando cluster](../m03-instalacao/f306-m03-a03-criando-cluster.md) →
