---
tipo: aula
curso: "Analista de Dados"
disciplina: "Docker do Zero: como usar e criar containers rodando Python"
modulo: "Máquinas Virtuais e Containers"
aula: 6
titulo: "Namespaces – Experimento com Hostname"
duracao: "06:46"
status: transcrita
conteudo_id: 66037
video_id: "52fca4d1-8754-4ba6-a2e8-c744b9d2e73e"
temas: []
---

# Namespaces – Experimento com Hostname

[Analista de Dados](../../00-analista-de-dados.md) › [Docker do Zero: como usar e criar containers rodando Python](../da18-docker-do-zero-como-usar-e-criar-containers.md) › [Máquinas Virtuais e Containers](da18-m01-maquinas-virtuais-e-containers.md)

← [CGroups – Experimento de Controle de Uso de CPU](../m01-maquinas-virtuais-e-containers/da18-m01-a05-cgroups-experimento-de-controle-de-uso-de-cpu.md) · [Quiz 1 – Docker do Zero: como usar e criar containers rodando Python](../m01-maquinas-virtuais-e-containers/da18-m01-a07-quiz-1-docker-do-zero-como-usar-e-criar.md) →

Material: <https://drive.google.com/file/d/1nhYUu4uW5O0axmXXjOQ6Rg3A0m42Ikt5/view>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente a nossa aula e agora vamos falar de namespace, mas antes eu queria completar uma coisinha da aula passada de cgroups. Para parar os processos, você pode fechar as abas normalmente, ou então dar o CTRL-C Eu tinha esquecido de dizer como parar os processos. E para deletar os grupos você vai fazer o comando sudo cg delete cpu 2.0 e o nome do grupo grupo 1, aliás, bota a senha, foi o primeiro grupo e depois o grupo 2 foi o segundo grupo. Os grupos eles são deletados quando você reinicia, então se você fechou a janela e reiniciou, eles não ficam permanentemente, então é só para completar o que ocorreu na aula passada. Então nesse novo experimento eu vou fazer o seguinte, fechar todas as abas aqui, fechar esse terminal, vou abrir outro terminal e basicamente o que a gente vai fazer é o seguinte, a gente vai criar dois namespaces e verificar a diferença entre eles de acordo com uma coisa bem específica. Bom, primeiro, o que é que o namespace faz? Ele isola a visão que um processo tem de algum recurso da máquina. O que a gente vai tentar isolar vai ser o nome da máquina, o hostname. Por exemplo, o hostname da máquina atualmente é daniel virtualbox e o objetivo aqui é a gente criar dois namespaces e dar nomes de hosts diferentes e ver que tem esse isolamento

**[01:42]** dessa visão desse nome de host. Então vamos lá, vamos pegar essa aba aqui e chamar de host, que vai ser o que eu não vou modificar, não vou colocar nome space nenhum aqui, uma nova aba que eu vou fazer os comandos referentes ao namespace 1 e uma nova aba que eu vou botar os comandos referentes ao namespace 2. Então vamos para o comando que se refere ao primeiro namespace. Então o comando para a gente criar um novo namespace é o unshare. Aí o tipo de namespace que vai ser criado vai ser um UTS. O namespace UTS, a gente tem uma tabelinha, se não me engano, na postila, ele tem a ver com o nome do host. É uma das coisas que ele limita a visão nesse namespace. Aí ele cria um processo bash dentro desse namespace com o comando, lembra da aula de cgroups, com os comandos hostname e execbash de novo. Então o que ele vai fazer? O que o comando hostname faz? Ele muda o nome de um host, então de uma máquina. Então no caso ele vai mudar o nome desse host para namespace 1 e vai executar o bash de novo. Então esse bash vai enxergar o nome desse host como sendo namespace 1. Então vou executar, ok, então eu estou dentro desse namespace e ele já está dizendo aqui, porque o nome do host ele é antes do arroba no prompt, é namespace 1. E se eu digitar só hostname

**[03:24]** sem nenhuma letra depois, ele vai dar o nome desse host, namespace 1. Eu vou fazer a mesma coisa para o segundo, só botar aqui para namespace 2. Eu vou verificar agora o nome desse host. Então está na namespace 2, então lá no namespace 1 continua sendo namespace 1 e lá em host continua sendo danielvirtualbox. Então eu tenho três processos agora, três bashes que enxergam, porque eles estão em namespaces diferentes, eles enxergam o nome da máquina, o hostname, como sendo diferentes e isso não seria possível antes do namespace, antes de existir essa funcionalidade do kernel, que foi introduzida e possibilitou a criação então de containers. Então não só isso está isolado por namespace, tem outros tipos de isolamento, mas se dá uma ideia que algo embutido só no kernel do linux, não tem lá no windows ou outros sistemas operacionais, é só para linux, que isola certos recursos a nível de processo. Não são vários processos que estão enxergando isso, é só um processo. No caso que processo está enxergando isso?

**[04:37]** O bash de cada namespace desses, tanto que o bash está enxergando o nome do host aqui, namespace 2 e namespace 1 e nesse aqui ainda é danielvirtualbox. Então tem esse isolamento. Então o docker erga esse isolamento, ele usa namespaces e assim você pode ter, por exemplo, uma máquina de verdade, um pc de verdade que se chama danielvirtualbox e dentro do docker ele tem um nome completamente diferente, por exemplo, meu servidor, então meu servidor de banco de dados e por aí vai. E tem outros recursos é claro que esse isolamento proporciona, uma visão diferente para recursos no sistema, por processo, o que é interessante, é diferente da máquina virtual, que o isolamento não é por processo, é isolamento de uma máquina inteira, então tem que ter um outro kernel, um monte de processos para ter esse isolamento e aqui o isolamento por processo, é um isolamento muito mais leve, tá certo?

**[05:34]** Então aí você tem uma revisão geral usando cgroups e usando namespaces como o docker utiliza essas ferramentas do kernel, do núcleo do linux para isolar processos e esses processos pensam que estão em outra máquina, eles não têm uma consciência de que eles estão em uma máquina diferente e esse isolamento pode ser replicado em outros lugares e é interessante porque você pode no seu ambiente de desenvolvimento ter esse isolamento de uma maneira, uma maneira x e no ambiente de produção esse mesmo isolamento da mesma maneira, ou seja, você consegue um ambiente isolado e repetido, um ambiente que pode ser imitado em outro lugar, isso garante um desenvolvimento muito mais fluido, tá bom? Então a gente fica aí e nas próximas aulas a gente vai ver na prática agora como o docker funciona com mais comandos e mais features que o docker tem que a gente não viu aqui nessa parte de cgroups e de namespaces até a próxima aula

---

← [CGroups – Experimento de Controle de Uso de CPU](../m01-maquinas-virtuais-e-containers/da18-m01-a05-cgroups-experimento-de-controle-de-uso-de-cpu.md) · [Quiz 1 – Docker do Zero: como usar e criar containers rodando Python](../m01-maquinas-virtuais-e-containers/da18-m01-a07-quiz-1-docker-do-zero-como-usar-e-criar.md) →
