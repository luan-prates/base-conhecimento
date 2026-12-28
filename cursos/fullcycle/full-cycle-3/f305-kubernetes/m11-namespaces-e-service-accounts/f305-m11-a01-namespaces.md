---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Namespaces e Service Accounts"
aula: 1
titulo: "Namespaces"
duracao: "06:52"
status: transcrita
conteudo_id: 6989
video_id: "68bef22f-70b6-4378-be10-0c0f566132e4"
temas: []
---

# Namespaces

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Namespaces e Service Accounts](f305-m11-namespaces-e-service-accounts.md)

← [Configurando e emitindo certificado](../m10-cert-manager/f305-m10-a02-configurando-e-emitindo-certificado.md) · [Contextos por namespace](../m11-namespaces-e-service-accounts/f305-m11-a02-contextos-por-namespace.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora nesse capítulo a gente vai tratar de alguns assuntos extremamente importantes, principalmente quando você for fazer deploy em produção da sua aplicação com o Kubernetes ou mesmo como que você vai conseguir separar os seus projetos na hora que você for fazer a instalação. Legal? Então, a primeira coisa que eu quero que você entenda muito bem agora é um conceito que a gente chama de namespace. Para que serve um namespace? O namespace basicamente é uma separação virtual, lógica, ali que a gente está fazendo o nosso cluster Kubernetes, para onde que a gente faz a instalação de cada coisa. Então, por exemplo, todas as vezes que a gente estava instalando qualquer coisa agora aqui no Kubernetes, a gente estava instalando esse camarada no namespace default. Olha só aqui na minha tela kubectl get pods. Você vai ver que ele vai responder aqui pra mim, ó, nenhum recurso foi encontrado no namespace default. Então, sempre quando a gente vai acessar o Kubernetes, quando a gente faz uma instalação e quando a gente não fala qual é o namespace, ele vai instalar tudo aquilo no nosso namespace padrão.

**[01:10]** Wesley, mas afinal de contas, para que serve o namespace? Vamos imaginar que eu tenho um projeto 1, então tudo que eu for instalar, eu vou instalar esse projeto 1 no namespace 1. Se eu for instalar um projeto 2 no namespace 2, eu consigo fazer essa separação. Mas o mais bacana de tudo é que quando eu estou trabalhando com esses dois projetos, eventualmente, se eu setar recursos do meu Kubernetes, eu posso falar que o namespace 1 tem tanto de recurso, e o namespace 2 tem menos recurso. O namespace 2 só tem um vcpu e 500 megas de memória. Então, um namespace não consegue extrapolar e prejudicar o outro ali no Kubernetes. Também em toda a parte de segurança, de acesso, você consegue fazer essa separação também com os namespaces.

**[01:59]** Então, o que eu sempre recomendo? Toda vez que você for criar um projeto específico, fazer um deploy de forma geral dentro de um projeto como um todo, crie um namespace específico para aquele projeto, porque vai ficar tudo muito mais separado. Uma outra coisa importante também que muita gente faz, é separar os namespaces com o ambiente de desenvolvimento e ambientes de produção. Eu, de forma geral, não recomendo, é melhor ter um cluster para cada coisa, mas se você só tem um orçamento para um cluster, você ainda pode separar, porque você pode ter a mesma aplicação em modo de desenvolvimento e a mesma aplicação em modo de produção. Então, você consegue fazer essas separações, criando namespaces diferentes. Deixa eu mostrar um pouco mais pra você aqui na prática. Olha só que interessante, se eu der um kubectl get namespaces, ou ns, ou namespaces, se você escrever, ele vai mostrar todos os namespaces que eu tenho aqui na minha máquina, na minha máquina não, nesse meu cluster. Então, eu tenho o default, sempre quando você não passa nada, você está utilizando o namespace default. Aí eu tenho aqui o kubenode lisi, kubepublic, kubesystem, etc. Então, o que acontece? Por exemplo, se eu der um kubectl get pods, e eu colocar "-n", ou seja, falando qual é o meu namespace, eu vou colocar igual a kube, por exemplo, system, olha só o que ele vai trazer pra mim, ele vai trazer todos os pods que estão rodando aqui pra mim, no meu kubesystem, e até agora a gente não tinha visto, de forma geral, esses pods rodando, por quê?

**[03:38]** Porque eles estão separados por namespaces, então fica muito melhor de você conseguir trabalhar e separar aí, de forma geral, as suas aplicações. Wesley, mas como que eu crio um namespace aqui utilizando o Kubernetes? Não é difícil, basicamente um comandinho kubectl create namespace, e o nome do meu namespace, eu vou chamar, por exemplo, de servidor, ou vou criar um namespace chamado de dev, por exemplo, então eu vou criar aqui, e está aqui criado agora o meu namespace, se eu der um kubectl get ns, você vai ver agora aqui que eu tenho esse meu namespace dev, que eu consigo trabalhar. Agora, todas as vezes que eu for fazer e subir um novo deployment, basta eu dar um kubectl apply "-f", o nome do meu arquivo .yml, por exemplo, "-s", igual a dev, por exemplo, e daí o que vai acontecer, ele vai fazer o provisionamento desse camarada aqui no dev para mim, no meu namespace dev. Também o que você pode fazer é o seguinte, quando você está num arquivo aqui de deployment, cadê meu arquivo de deployment, a gente vai ver mais isso na prática, nesse meu arquivo de deployment, por exemplo, o que a gente vai fazer? Quando chega aqui na especificação, o que eu vou fazer? Eu vou colocar também o meu namespace, será que é na especificação? Namespace, eu acho que não é na minha especificação, aqui eu coloco namespace dev aqui pra gente. Então, de forma geral, o que acontece?

**[05:16]** Nós precisamos sempre citar aí todo o processo do namespace para a gente conseguir organizar. Tudo que a gente fez, todos os exemplos que a gente fez, ou se você vai subir somente qualquer coisa muito simples no kubernetes, não tem problema, bota no default. Mas, de forma geral, a via de regra, um namespace por projeto é o que eu recomendo. Mas, de qualquer forma, a criatividade de cada um é o limite. Então, você pode organizar o seu cluster da forma que você melhor entender. Então, você pode organizar por namespaces, por projetos, eu posso ter um namespace chamado dev-projeto-1, dev-projeto-2, dev-projeto-3 e prod-projeto-1, prod-projeto-2, prod-projeto-3, ou somente dev com tudo que é rodado com dev e o prod com os namespaces que você quer.

**[06:06]** Então, você consegue organizar da forma que você achar melhor, realmente, quando você está falando aí em namespace. O que eu quero fazer agora aqui com você? Eu vou querer criar um novo deployment, a gente vai brincar um pouco com esse cara, pra gente falar, inclusive, um pouco mais sobre segurança, porque quando a gente está trabalhando com o Kubernetes, a gente tem alguns riscos que o Kubernetes ele traz as coisas bem abertas, de forma geral, para você. No próximo vídeo, a gente vai falar sobre isso e, obviamente, a gente vai continuar falando, consequentemente, sobre namespaces. Maravilha? Então, vamos lá para o nosso próximo vídeo. E aí

---

← [Configurando e emitindo certificado](../m10-cert-manager/f305-m10-a02-configurando-e-emitindo-certificado.md) · [Contextos por namespace](../m11-namespaces-e-service-accounts/f305-m11-a02-contextos-por-namespace.md) →
