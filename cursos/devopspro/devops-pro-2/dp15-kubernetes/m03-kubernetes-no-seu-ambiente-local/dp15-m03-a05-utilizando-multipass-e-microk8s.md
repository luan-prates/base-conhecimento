---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Kubernetes no seu Ambiente Local"
aula: 5
titulo: "Utilizando Multipass e MicroK8S"
duracao: "09:01"
status: transcrita
conteudo_id: 84
video_id: "3b1e8bb1-3f02-468b-853c-becf7a512816"
temas: []
---

# Utilizando Multipass e MicroK8S

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Kubernetes no seu Ambiente Local](dp15-m03-kubernetes-no-seu-ambiente-local.md)

← [Multipass Linux](../m03-kubernetes-no-seu-ambiente-local/dp15-m03-a04-multipass-linux.md) · [MicroK8S](../m03-kubernetes-no-seu-ambiente-local/dp15-m03-a06-microk8s.md) →

## Transcrição

**[00:00]** Com o multipass instalado, criar minha primeira máquina virtual é muito simples. Eu consigo utilizar aqui, multipass, launch, launch, "-n", para colocar o nome da minha máquina virtual, vou botar K8S, "-c", eu coloco quantos núcleos eu quero utilizar de CPU, quantas CPUs eu vou utilizar aqui nessa máquina virtual. Menos M, para colocar, no caso aqui eu vou colocar 2. Menos M, para especificar quanto de memória eu vou utilizar. Aqui no caso eu vou utilizar, sei lá, 4 GB. Vou colocar 2 GB. 2 GB de memória. E quanto de disco que eu vou utilizar, coloco aqui menos D, vou utilizar 20 GB.

**[00:53]** Então ele vai criar para mim uma máquina virtual com essas características. Eu posso também escolher a versão do Ubuntu que eu vou utilizar aqui, mas no caso eu vou utilizar a default do multi pés do enter ele vai criar ea minha máquina virtual vai baixar a imagem do mundo e vai fazer a criação dessa minha máquina virtual Agora eu já estou com a minha máquina aqui criada. Agora que eu criei uma máquina virtual, vamos dar uma olhada mais profundamente no que o MultiPath é capaz de fazer. Uma coisa que eu posso fazer é utilizar o MultiPass list para ver quais máquinas estão rodando aí eu consigo ver o IP da máquina caso eu queira acessar a gente vai inclusive utilizar isso lá na frente ver o estado da máquina ver qual é a imagem que está rodando e para executar algum comando na minha máquina eu posso fazer de duas formas diferentes eu posso entrar na máquina utilizando o multipass shell k8s ele vai habilitar o shell interno para mim eu vou acessar a máquina diretamente só tanto que aqui ó mudou eu tô com um Ubuntu k8s aí eu posso pwd, eu estou no diretório da home, posso colocar aqui um arquivo test.txt até aqui, ó, com arquivo posso botar lá, ó cat test

**[02:45]** beleza, eu posso sair do cursor, ou eu posso executar simplesmente um comando sem entrar no shell sem nada, só executar o comando utilizando o multipass exec k8s e tá aqui, ó cat test.txt e olha lá o meu arquivo aparece aqui o print do meu arquivo, então tem essas duas formas de fazer a execução de comando eu posso colocar multipass exec ou o multipass exec ou o multipass shell. Aí depende do que você vai fazer. Se você quiser fazer alguma coisa, executar um script lá dentro, ou algo que você não precisa do cursor, é só utilizar o multipass exec. Uma outra coisa que eu posso fazer também é utilizar o multipass mount. O multipass mount ele vai montar um diretório da minha máquina física na minha máquina virtual então vamos fazer aqui um exemplo eu vou pegar aqui o meu diretório atual é o user Fabrício, vou copiar esse cara aqui certo e vou utilizar o multi pass mount mount colo aqui e bota k8s eu vou botar aqui no diretório raiz e vou botar externo e vou botar externo

**[04:29]** ele vai montar para mim o diretório vamos ver agora como é que ficou. Vou entrar lá no... Multispath Shell K8F. Beleza, entrou lá. Vou entrar no diretório raiz. Olha lá. Tem aqui a pasta externa. Vou ver aqui. Está lá. Tudo no meu diretório mapeado, se eu quiser por exemplo colocar um arquivo aqui, testexterno.txt beleza eu saí aqui saí para o cursor e está aqui o meu arquivo testexterno.txt na minha máquina local caso eu queira desmontar esse diretório, queira fazer um unmount, eu faço multipass unmount k8s vou executar o shell novamente o externo está aqui mas provavelmente não está mapeado. Olha lá, não está mais mapeado.

**[06:14]** Ele só está com a pasta lá e manteve a pasta que foi criada para fazer a montagem da minha máquina externo. Outro recurso que a gente pode utilizar também é o multipassinfo multipassinfo multipassinfo k8s tem que colocar o nome da... o nome da máquina externa, na máquina interna, eu consigo mais detalhes sobre aquela máquina virtual, quando está utilizando de disco, quando está utilizando de memória então caso você veja que está travando alguma coisa que você está utilizando você pode ver quanto que está consumindo aqui de recurso da sua máquina virtual e caso eu não queira mais utilizar essa minha máquina, eu posso dar um delete.

**[07:29]** Só que se você notar aqui, dar um delete, ele tá com status aqui ó, de deleted, eu ainda não deletei ele completamente, eu falei ó, eu quero deletar então nesse estado aqui eu consigo recuperar caso eu queira utilizando multipass e cover a8s e vai estar novamente a minha máquina mas agora eu quero fazer um delete real da minha máquina delete k8s se eu listar novamente, está lá deleted para eliminar de vez, para colocar, pô, não quero mais eu uso o multipass purge ele vai lá e deleta a minha máquina então com isso a gente viu aqui como criar máquinas utilizando o multipass agora a gente vai partir para a utilização do multipass com o micro k8s

---

← [Multipass Linux](../m03-kubernetes-no-seu-ambiente-local/dp15-m03-a04-multipass-linux.md) · [MicroK8S](../m03-kubernetes-no-seu-ambiente-local/dp15-m03-a06-microk8s.md) →
