---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Falando sobre Segurança"
aula: 4
titulo: "NetworkPolicy"
duracao: "17:15"
status: transcrita
conteudo_id: 153
video_id: "d02de190-0157-4dd6-baf6-e726ba7d5b33"
temas: []
---

# NetworkPolicy

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Falando sobre Segurança](dp15-m20-falando-sobre-seguranca.md)

← [NetworkPolicy](../m20-falando-sobre-seguranca/dp15-m20-a03-networkpolicy.md) · [ServiceAccount e RBAC](../m20-falando-sobre-seguranca/dp15-m20-a05-serviceaccount-e-rbac.md) →

## Transcrição

**[00:00]** Como exemplo, eu vou criar aqui um deployment e nele vai ter um pod rodando o Nginx. E em seguida, nós vamos utilizar aqui um outro pod para executar um comando curl, sempre ali nesse pod com Nginx, utilizando um service, para ver o comportamento em relação ao que eu vou alterar aqui em relação a regras de network policy. Então vou criar aqui nginx.yaml, vou utilizar aqui o próprio autocomplete, vocês já estão cansados de saber como faz aqui o deployment. Vou vir aqui, nginx, e aqui na imagem também vou utilizar engine x não vou colocar a tag é demonstração só a gente vai fazer aqui com fim de estudo mas o ideal é que tenha tag aqui definindo qual versão que eu tô utilizando essa imagem que eu estou utilizando dessa imagem.

**[01:06]** Vou também utilizar aqui o mesmo arquivo. Aqui é o exemplo de mais práticas. Mas o fim aqui é outro. Beleza. O nome eu vou colocar Nginx também. Nginx. Está aqui 80. Oa, 80 também, beleza, tá criado aqui meu deployment. Vou executar aqui, kubectl apply f enginex, tá, criou, kubectl get all ele retorna tudo está criando aqui já o container deixa eu dar mais um tempinho para ele criar e agora eu vou fazer um teste kubectl port forward E agora eu vou fazer um teste. CUBICTR, port, forward, service, Nginx, 808080.

**[02:16]** Fiz um byte aqui com a minha porta local. Deixa eu abrir aqui o browser. E vai ter que mostrar o engine.exe então beleza, está funcionando. Agora vou executar aqui o pod, executando o curl para poder comunicar com esse pod utilizando o cert. kubectl run "-vi", porque eu vou entrar em modo iterativo, menos menos tty, para utilizar o tty, image, kubedev.io, barra, ubuntu curl. Vou utilizar aqui o latest também, ping test, é o nome do meu pod, ping test é o nome do meu pod restart never rm para remover assim que ele terminar a execução com http dois pontos barra barra em diné ele vai criar e o pode executar o comando e sair retornou aqui a página do indianex então. Welcome to Indynex.

**[03:45]** Então, beleza. Eu estou tendo comunicação com esse meu pod. Agora, eu vou criar um Network Policy com uma regra aqui. Vou definir uma regra para limitar o acesso a esse pod. Vou vir aqui. Vou botar aqui. Policy. Opa. Policy. Ponto. E é, irmão. E agora, eu vou criar o network policy .k8s.io barra v1 kind vai ser network policy metadata name eu vou colocar aqui nginx policy certo agora especifico em genex policy certo, vem aqui, agora especifico a minha policy primeira coisa é selecionar quem vai ser afetado, então eu vou colocar aqui ó pod select, que eu vou afetar todo pod que tiver um match labels ou posso colocar um match expression também, mas eu vou utilizar aqui o Match Labels.

**[05:09]** Eu vou botar App Engine X. Beleza? Por quê? Porque é esse pod aqui, App Engine X. Depois, eu vou colocar aqui quais políticas que vão ter aqui nesse manifesto. No caso, eu vou colocar a política tanto de ingress quanto de egress, ou seja, tanto de entrada quanto de saída. Vou tirar esse aspas, não precisa. Vou colocar aqui, ó, ingress e embaixo o egress entrada e saída ok agora aqui eu vou colocar a política de ingress coloco aqui from opa certo from e eu vou colocar o meu podselector.

**[06:07]** Podselector eu vou colocar matchlabel, mesma coisa. Eu posso botar expressions. Eu vou colocar aqui matchlabels. O app. Ubuntu. Ou seja, eu só vou permitir acesso a esse pod. Outro pod que tenha o app Ubuntu como label, senão não vai ter acesso. Vem aqui, coloco as portas que vai ter acesso, no caso vai ser a porta 80. Opa, 80. Acertar aqui a inventação e o protocolo vai ser o TCP então posso restringir tanto porta quanto protocolo agora eu vou colocar a regra de egress aqui no caso não é from é o to e a regra eu posso até copiar daqui ó não tem problema nenhum copio aqui mesma vai ser a mesma coisa mas pode ser diferente também não tem problema aqui no caso não é e tá pronto aqui o meu network policy então nenhum outro pod que não tenha um label app ubuntu vai ter acesso a esse pod deixou aplicar kubectl apply f policy apliquei aqui tudo bem ctrl

**[07:49]** describe policy deixa eu botar aqui qual é o nome nginx policy copy describe network policy network policy Ele me mostra a regra de policy PodSelector, App, Nginx Allowing English Traffic da porta 80 PodSelector, App, Ubuntu e Agress mesma coisa se eu vier agora lá no meu pod Tá aqui ó Descrição Não muda aqui nada Certo?

**[08:53]** Não tem aqui nada diferente Mas vamos ver como é que fica O meu Claw lá utilizando O meu pod Sem a label Cub Deixa eu aproveitar aqui aqui comando aqui ó mesmo comando vou executar e a la ele deu um time out, meu network policy já foi aplicado. Vamos testar agora como funciona se eu coloco a label. Vou aproveitar aqui o comando, mas eu vou adicionar uma label aqui. Aqui, olha. L app igual a Ubuntu.

**[09:45]** Executo. Olha lá, funcionou então se eu executo com ubuntu funciona sem ubuntu vai dar timeout olha lá, timeout vamos fazer um teste agora utilizando o curl o mesmo curl com o label app ubuntu só que em outro namespace vou criar aqui um namespace kubectl create namespace vou utilizar aqui curl mesmo Fiz aqui com o mesmo. Ok. Agora eu vou aproveitar esse comando. Cadê? Opa.

**[10:32]** Aqui, Ubuntu. Só que eu tenho que completar aqui colocando o namespace. Default. .svc.cluster.local ponto svc ponto cluster ponto local que assim eu vou conseguir acessar aquele service lá no namespace default utilizando o nome completo dele no cluster kubernetes executo Ah, putz, não coloquei aqui o namespace, ele executou no default. Vou ver aqui, vou botar "-n curl", agora sim, faz certo que dá certo. Ah lá, dessa vez ele tomou timeout.

**[11:23]** É até bom que eu errei aqui, que tem os dois comparando. Por que isso? Porque o Network Policy, vamos voltar lá para o arquivo, ele está selecionando apenas o pod. Isso porque ele só considera pods desse namespace. Para poder considerar pods de outros namespaces, para eu trabalhar com outros namespaces, eu preciso adicionar aqui o namespace selector e a mesma coisa, eu coloco match labels e vou colocar aqui, sei lá, NS enginex então o namespace tem que ter também essa label NS NGINX. Copio aqui também para colocar aqui embaixo.

**[12:11]** Certo? Beleza. E eu coloco aqui, deixa eu salvar, kubectl, apply, f, executar aqui essa atualização atualizei beleza agora eu preciso adicionar essa label também no namespace cubctl label namespace igual fizemos lá com o node o namespace curl e eu vou colocar ns igual enginex executo aqui tá com label ok agora eu posso repetir o processo deixa eu pegar aqui ó o namespace curl aqui é label agora, o app Ubuntu. Se eu executar, funciona.

**[13:07]** Ele retorna para mim o crawl lá, o resultado, numa boa. Agora, um ponto muito importante nessa configuração, que você tem que considerar é o seguinte. Isso aqui, essa configuração com podselector e o namespace, é diferente disso aqui Desse caso aqui Que eu coloco um traço também na frente do namespace selector Por quê? Dessa forma eu estou criando uma regra em que Eu aceito tanto do podselector no meu namespace No namespace que está esse pod, que no caso é o Apple Ubuntu, mas tem que estar no default, ou de qualquer chamada desse namespace.

**[13:55]** Então, por exemplo, se eu salvar aqui agora e aplicar, deixa eu limpar aqui, deixa eu aplicar esse cara o que que vai acontecer ele vai aceitar tanto esse que eu aqui ó executar dessa forma aqui com o app ubuntu ele vai funcionar e a funcionou de boa quanto também se eu executar dessa forma aqui ó tirando a label eu tirar label ele também vai funcionar porque porque a lei aqui não vai fazer diferença também funciona. Se eu aplicar novamente alterando aqui ó, deixa eu botar aqui ó, vou aplicar agora o arquivo aplicou aqui executar o clã sem a label agora ele não pode funcionar porque eu tenho a regra de que ele tem que ser do nem espelha lá com a leblon nscl ns engine que no caso o COW obedece, e também precisa ter a label a app Ubuntu.

**[15:30]** Então, esse caso aqui, ele não funciona. Olha lá, não aceitou. Por quê? Porque não tem a label. Se eu colocar agora a label, ele aceita. Por quê? Porque a regra está definida através do namespace e de um podselector coloco aqui ó l app igual o ubuntu executo e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí e aí além dessas duas regras eu também posso colocar nesse nesse bolo aqui de regras eu posso colocar também bloqueios por ip posso colocar um block, onde eu coloco O range de IP que eu acesso Eu posso botar aqui 17.0.0 16 Esse range aí Vai estar bloqueado Eu posso colocar também Exceções Aqui, except Coloco aqui as exceções na minha regra aqui de network policy.

**[16:51]** Isso daí é bom quando você coloca serviços externos acessando o seu Cluster Kubernetes. Se você sabe o IP lá, você coloca um range ali que você aceita. e o IP você coloca um range que você aceita. Então é assim que funciona o Network Policy, que eu trabalho com essas restrições de acesso ao meu pod utilizando o Network Policy.

---

← [NetworkPolicy](../m20-falando-sobre-seguranca/dp15-m20-a03-networkpolicy.md) · [ServiceAccount e RBAC](../m20-falando-sobre-seguranca/dp15-m20-a05-serviceaccount-e-rbac.md) →
