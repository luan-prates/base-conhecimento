---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "Introdução ao mundo dos containers"
aula: 4
titulo: "Containers vs Maquinas virtuais"
duracao: "09:13"
status: transcrita
conteudo_id: 14561
video_id: "bbbccd5c-8304-494c-871f-71160992be16"
temas: []
---

# Containers vs Maquinas virtuais

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [Introdução ao mundo dos containers](f404-m01-introducao-ao-mundo-dos-containers.md)

← [Principais característica](../m01-introducao-ao-mundo-dos-containers/f404-m01-a03-principais-caracteristica.md) · [Isolamento de recursos com namespaces e cgroups](../m01-introducao-ao-mundo-dos-containers/f404-m01-a05-isolamento-de-recursos-com-namespaces-e-cgroups.md) →

## Transcrição

**[00:00]** Bom pessoal, chegou a hora de a gente falar especificamente sobre containers e máquinas virtuais. Eu já dei um spoiler antes, eu acabei falando para vocês um pouco antes sobre isso, mas agora chegou a hora de a gente falar especificamente sobre esses caras. Então é o seguinte, máquinas virtuais. virtuais, tá? Cada VM, né, ou máquina virtual, ou virtual machine, ela executa um sistema operacional completo, incluindo kernel, utilizando um hypervisor para gerenciar máquinas virtuais no mesmo hardware. Isso resulta em maior consumo de recursos, maior tempo de inicialização e menor eficiência em termos de uso de memória e CPU.

**[00:50]** Wesley, o que você acabou de falar é que máquinas virtuais são ruins? Galera, de jeito nenhum. Inclusive, toda vez de um cloud provider que você vai subir um container ou você vai rodar o Kubernetes, as máquinas que estão sendo executadas por baixo são máquinas virtuais. A não ser que você utilize uma opção de bare metal ou qualquer coisa desse tipo, tá? Mas aqui para a gente é importante você entender essa característica e o porquê que a gente está gerando essa comparação, tá? Por quê? O que acontece é o seguinte. Eu tenho o meu sistema operacional pai, o meu Windows ali, tá? Existe ali uma camada própria ali, né, que é provida, que normalmente a gente chama ali de hypervisor, tá?

**[01:40]** E tem diversos softwares, diversas implementações, tem até hardware que consegue habilitar esses tipos de coisa para habilitar para a gente a virtualização. O que é a virtualização? É você poder criar outros sistemas operacionais dentro de um sistema operacional host principal. É basicamente isso que acaba acontecendo. Então, se eu quero criar cinco máquinas virtuais, eu vou instalar cinco sistemas operacionais dentro da minha máquina. Agora, o grande ponto aí é que vamos imaginar que para subir uma máquina Linux eu precise de um vCPU e dois gigas de RAM. Então, se eu quero instalar máquinas virtuais, 5 máquinas virtuais, eu vou precisar pelo menos de 5 vCPU, ok?

**[02:31]** E 10 GB de RAM. Mesmo que seja para eu executar um programinha que rode utilizando apenas 1 MB de memória. Então, olha só que interessante. Normalmente, quando a gente utiliza a máquina virtual para rodar aplicações que nós desenvolvemos e essas aplicações não necessitam tantos de recursos computacionais, o que acontece? A gente acaba desperdiçando, porque só para subir a máquina virtual, a gente já precisa de memória, de CPU, só para o sistema operacional virtual fazer o boot. E por isso que a gente fala que a gente tem menos eficiência em memória e CPU, e além disso, como é uma máquina, você precisa inicializar, ela precisa fazer o boot e tudo mais.

**[03:24]** Legal? Então, essas são as características de máquinas virtuais. Se você já trabalha com isso já faz um tempo, posso estar chovendo no molhado, mas é importante a gente alinhar os conceitos aqui, legal? E agora a gente vai pra parte de containers, tá? Então, como é que funciona o container? Os containers eles compartilham o kernel do sistema operacional do host. Então se eu estou rodando um container na minha máquina Linux, todas as chamadas para o sistema operacional que o meu container precisa fazer, ele vai usar o kernel do meu próprio Linux. Ou seja, o meu container, ele não precisa ter um próprio kernel. Legal? Ou seja, além disso, ele consegue isolar apenas os aplicativos e as suas dependências.

**[04:11]** Isso os torna significativamente mais leves, permitindo um uso mais eficiente de recursos e uma inicialização quase que instantânea. Containers são ideais para cenários que exigem rápida escalabilidade e alta densidade de aplicativos em um único host. O que eu estou querendo dizer é que eu consigo criar milhares, dependendo dos meus recursos computacionais, de containers dentro de uma máquina. E esses caras vão inicializar rapidamente. E eu consigo falar que se esse meu programa vai utilizar 200 MB de memória, eu falo ali, 200 MB é o que o meu container precisa. E eu não vou precisar de 2 GB para manter o sistema operacional rodando, para eu executar um software com 200 MB de memória ou qualquer coisa desse tipo.

**[05:07]** Então, a grande diferença é que com container eu tenho um único host, onde tudo é compartilhado pelos containers, os containers compartilham tudo que o host tem, o kernel do host e tudo mais, onde as máquinas virtuais já não fazem, elas trabalham com uma independência maior do host. Legal? Agora, para a gente visualizar, existe essa imagem famosa que é retirada do site da Docker. Inclusive, pessoal, eu vou deixar para vocês todas as referências que eu estou utilizando para fazer essa apresentação e também com os tutoriais, os laboratórios que a gente vai seguir aqui, beleza? Então, é o seguinte, olha só essas duas imagens, tá? A imagem da esquerda é onde a gente está falando de máquinas virtuais, tá?

**[05:57]** Então, eu tenho toda a minha infraestrutura e um hypervisor. Esse hypervisor, o que ele faz no final das contas? É o componente que possibilita você trabalhar com a virtualização. Então, em cima disso, a gente cria diversas máquinas virtuais, nesse caso aí a gente tem três máquinas virtuais, né? A primeira máquina está rodando a aplicação A, a segunda a aplicação B e a terceira a aplicação C. Agora, se você perceber, às vezes essas aplicações são super simples e pequenas, mas assim ainda eu preciso ter um sistema operacional rodando. Legal? Então é essa que é a ideia quando a gente está falando de containers e máquinas virtuais. Agora, aqui na direita a gente tem uma... tem aplicações containerizadas.

**[06:50]** O que isso significa? Eu tenho ali a minha infraestrutura normal, eu tenho o meu sistema operacional rodando, nesse caso Linux, e em cima eu tenho um runtime para rodar meu container. Nesse caso aí está escrito docker, tá? Mas você vai perceber que não necessariamente é o docker que vai ser utilizado como container runtime. Inclusive, nesse curso aqui, a gente não vai utilizar o docker como runtime. Legal? Então, e olha só, em cima do runtime, nesse caso aqui do docker, eu consigo rodar diversos containers. E quando eu rodo esses containers, no final das contas, eu não estou precisando instalar sistemas operacionais ali dentro, porque tudo está sendo gerenciado ali pelo runtime.

**[07:41]** Então, o runtime, ele executa os containers baseados em toda uma especificação que é feita para eles, e quando os containers, em sua execução, precisam chamar recursos, processos ou qualquer coisa ali, essas chamadas vão ser redirecionadas para o kernel do host ali para a gente. Então, por isso que eu consigo criar muitos containers, eles conseguem ser muitos leves, e cada container ali, no final das contas, é um processo que vai estar rodando para o sistema operacional. Bem diferente desse approach aqui das máquinas virtuais. O mais interessante é o que eu já falei para vocês, é que eu consigo criar uma máquina virtual Linux, por exemplo, e dentro do Linux eu posso instalar o Docker e rodar meus containers.

**[08:30]** E é o que mais acontece hoje em dia nos ambientes de cloud ou qualquer coisa parecida. Inclusive, os exemplos que a gente vai fazer aqui, nós vamos fazer num Linux, mas como eu estou rodando a minha máquina num Mac, eu precisei instalar uma máquina virtual Linux para que a gente possa fazer os exemplos tá então olha só que interessante máquina virtual não é ruim a característica dela é diferente tá tanto que você pode utilizar esses dois caras de forma combinada que é inclusive que a gente vai fazer nesses exemplos aqui a seguir. Belezura? Bacana? Então, próximo vídeo a gente vai falar sobre isolamento de recursos. Vamos nessa.

---

← [Principais característica](../m01-introducao-ao-mundo-dos-containers/f404-m01-a03-principais-caracteristica.md) · [Isolamento de recursos com namespaces e cgroups](../m01-introducao-ao-mundo-dos-containers/f404-m01-a05-isolamento-de-recursos-com-namespaces-e-cgroups.md) →
