---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Introdução e primeiros passos"
aula: 4
titulo: "Container runtimes e Docker"
duracao: "04:15"
status: transcrita
conteudo_id: 14756
video_id: "02a649b1-bc41-4ad3-b22f-600a08540b12"
temas: []
---

# Container runtimes e Docker

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Introdução e primeiros passos](f402-m02-introducao-e-primeiros-passos.md)

← [Containers vs Maquinas Virtuais](../m02-introducao-e-primeiros-passos/f402-m02-a03-containers-vs-maquinas-virtuais.md) · [Docker e contexto em que foi criado](../m02-introducao-e-primeiros-passos/f402-m02-a05-docker-e-contexto-em-que-foi-criado.md) →

## Transcrição revisada pela plataforma

Agora que entendemos mais sobre como funciona a ideia de container e a diferença entre uma máquina virtual e um container, vamos falar sobre o Docker e os container runtimes. Primeiramente, container runtime é um software que permite a execução de containers. Isso significa que ele possui todas as especificações necessárias para que um container possa ser executado. Atualmente, essas especificações são padronizadas, e ao longo do curso veremos como isso funciona.

A Docker, junto com outras empresas, criou há alguns anos a iniciativa chamada Open Containers Initiative. Essa iniciativa estabeleceu uma padronização que permite que qualquer container seja executado da mesma forma, independentemente do container runtime utilizado. Por exemplo, se você usar um container runtime diferente do Docker, como o Podman, poderá executar o mesmo container sem problemas. Essa padronização é fundamental para garantir a interoperabilidade entre os diferentes runtimes e facilitar o uso de containers em diversos ambientes.

Toda vez que falarmos em container runtime, estamos nos referindo à ferramenta que executa containers e que segue especificações para garantir a compatibilidade. É importante entender esse conceito, e, como o curso é focado no Docker, trarei mais informações sobre essa tecnologia específica, sem entrar em detalhes sobre outros runtimes. No entanto, é relevante destacar que o Docker não foi o primeiro a rodar aplicações em containers. Em 2008, por exemplo, surgiu o LXC (Linux Containers), que utilizava recursos do Linux, como namespaces, e cgroups. Os namespaces permitem o isolamento de processos, rede e outros elementos, enquanto os cgroups possibilitam o controle dos recursos computacionais alocados, como limite de CPU ou memória. Com essas funcionalidades, era possível isolar processos e definir limites para seu uso de recursos, como apenas uma vCPU ou 500 MB de memória.

O Docker, criado posteriormente por uma empresa que será abordada mais adiante no curso, revolucionou a forma de trabalhar com containers. Não é possível falar sobre Docker sem mencionar a história dessa empresa, pois elas estão profundamente interligadas. Apesar disso, é fundamental entender que o conceito de container não foi criado pelo Docker, mas sim aprimorado por ele.

A Open Containers Initiative pode ser acessada em *opencontainers.org*, onde você encontrará mais informações sobre essa padronização. Embora o Docker e a empresa Docker sejam altamente relevantes no mundo dos containers, é importante lembrar que eles não foram os criadores do conceito. Existem diversos container runtimes no mercado, e no próximo vídeo vamos falar especificamente sobre o Docker.

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente entendeu mais sobre como é que funciona a ideia do container e a diferença de uma máquina virtual para um container, eu quero falar agora sobre o Docker e sobre container runtimes. Então, primeiramente, container runtime é um software que permite a execução de um container. Então, isso significa que ele tem todas as especificações para que um container possa ser executado. E a gente vai perceber que ao longo do curso, essas especificações nos dias de hoje são padronizadas. A Docker, junto com algumas outras empresas, há alguns anos atrás, eles criaram uma iniciativa chamada Open Containers Initiative.

**[00:49]** E essa iniciativa fez com que houvesse uma padronização para que tudo que for container possa ser executado da mesma forma. Então, se eu tenho um outro container runtime, diferente do Docker, por exemplo, sei lá, como um Podman, por exemplo, você vai conseguir executar esse mesmo container da mesma forma, né? E pra isso tem que ter toda uma padronização. Então, toda vez que a gente falar em container runtime, é o cara que consegue fazer a execução desse container e normalmente esses caras, eles seguem uma especificação para que tudo que eu crie num container ele possa ser rodado em outro container runtime. Então, isso aí é super importante você entender esse tipo de conceito.

**[01:35]** E, novamente, o Docker é um container runtime e como esse curso hoje é especificamente sobre Docker, eu vou trazer mais informações, obviamente, sobre a tecnologia e não vou ficar falando sobre outros containers runtime. Mas o ponto que eu quero que você entenda é que o Docker não foi o primeiro cara a conseguir rodar aplicações em containers. Você vai perceber que lá atrás, lá em 2008, surgiram iniciativas. A iniciativa mais famosa é chamada de LXC, ou Linux Containers. E esse cara começou a utilizar recursos do próprio Linux, de funcionalidades do Linux que foram criadas ao longo do tempo, como namespaces, que são caras que conseguem fazer o isolamento de processos, rede e tudo mais, e um outro cara chamado de Cgroups, que possibilita você fazer isolamento de recursos computacionais.

**[02:32]** Então, a ideia é que eu possa criar um isolamento de processo e falar que esse processo só pode utilizar esses recursos computacionais. Só um vCPU, só 500 megas de memória ou qualquer coisa desse tipo, tá? E ao longo dos anos você vai perceber que o Docker foi criado por uma empresa e a gente vai falar especificamente sobre essa empresa e sobre essa história. É muito louco porque não dá para falar do Docker sem falar da empresa, ok? Então, por isso que eu estou querendo deixar aqui cada vez mais claro que são duas coisas separadas, mas ao mesmo tempo elas aí estão super entrelaçadas, interligadas, tá? Mas, assim, a clareza que eu quero trazer para você, né, e eu já falei aqui diversas vezes, é entender essa ideia básica do container, mas ser muito mais prático para que você coloque isso no seu dia a dia, sei lá, hoje você mesmo já consegue sair trabalhando com tudo isso.

**[03:37]** Então, essa é a nossa ideia, mas é importante você entender, a gente tem essa iniciativa, Open Containers Iniciativa você pode acessar opencontainers.org pra entender essa ideia toda mas entenda que apesar do Docker e da Docker terem, eu acho que a maior relevância no mundo dos containers entenda que eles não são os criadores da ideia dos containers e a gente tem diversos containers de runtime e no próximo vídeo a gente vai falar especificamente sobre o docker então vamos nessa

---

← [Containers vs Maquinas Virtuais](../m02-introducao-e-primeiros-passos/f402-m02-a03-containers-vs-maquinas-virtuais.md) · [Docker e contexto em que foi criado](../m02-introducao-e-primeiros-passos/f402-m02-a05-docker-e-contexto-em-que-foi-criado.md) →
