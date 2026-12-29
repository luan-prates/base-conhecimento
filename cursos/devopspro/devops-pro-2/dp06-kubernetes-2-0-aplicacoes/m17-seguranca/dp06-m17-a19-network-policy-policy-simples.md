---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 19
titulo: "Network Policy - Policy Simples"
duracao: "10:24"
status: transcrita
conteudo_id: 870
video_id: "f24b45e8-4859-45bb-948b-44b15b759988"
temas: []
---

# Network Policy - Policy Simples

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [Network Policy - Kind com CNI](../m17-seguranca/dp06-m17-a18-network-policy-kind-com-cni.md) · [Network Policy - Policy com restrição no namespace](../m17-seguranca/dp06-m17-a20-network-policy-policy-com-restricao-no-namespace.md) →

## Transcrição

**[00:00]** Bom, então agora vamos começar a trabalhar aqui com o Network Podes. Eu vou começar aqui com um exemplo bem simples. Se eu vir aqui, CubeCTL, GetAll, eu tenho o pod aqui com o Nginx rodando e eu vou ter aqui também o service Nginx. Se eu vir aqui agora e criar um pod dentro aqui do meu cluster, utilizando o CubeCTLl run, vou botar aqui o nome dele de curl, vou colocar aqui no mesmo namespace, namespace default, e utilizar aqui a imagem, fabricio-veronês-ubuntu-curl, que é aquela imagem que eu tenho o curl ali para poder executar requisições, utilizando aqui o "-it", it para entrar em modo interativo botar aqui um só né muito vou botar aqui o rm também para ele remover assim que eu sair do meu pode e eu vou utilizar aqui o barra bem barra best então agora eu tenho um pode que eu quero fazer uma chamada lá no enginex acessando o CES tá aqui ó já criou e se eu vir aqui agora executando o curl http opa http:// enginex ele funciona a gente já fez isso aqui até antes em outras aulas mas agora eu vou fazer o seguinte eu vou criar aqui um um manet work policy bloqueando é o acesso desse meu pode aqui pra o que o meu enginex certo vão começar a criar algumas regras aqui

**[01:41]** e acabar com essa bagunça liber liberar o acesso só pra alguns pods. Certo? Então vamos lá, vou criar aqui o meu manifesto do Network Policy, beleza? Deixa eu abrir aqui o VS Code e agora pra fazer isso eu tenho que criar o objeto Network Policy e aí eu vou criar aqui um outro arquivo YAML chamado network-policy.yaml E agora o que eu vou fazer aqui? Eu vou criar o meu objeto de network-policy Vou usar aqui o API version, botando aqui networking.k8s.io barra v1, que é o API group do network policy. Vou criar aqui o objeto, kind network policy, certo?

**[02:37]** E depois eu vou botar aqui o metadata, colocando aqui o name, web-color-policy metadata na colocando aqui o name web traço color traço policy botar aqui o namespace que no caso aqui vai ser o default certo e vou colocar aqui o spec essa regra aqui de seleção né eu quero que esse network policy, ele seja aplicado lá no meu pod do Nginx. Então o que eu vou fazer aqui? Eu tenho que criar um pod selector que pegue lá o meu pod do Nginx. Então eu vou utilizar aqui o pod selector e aí eu boto aqui o match labels, selecionando aqui os pods do meu Nginx, que tem lá, deixa eu pegar aqui no manifesto qual é aqui a label a label dele aqui agora é app nginx então eu venho aqui beleza tranquilo bota aqui o app nginx e aí eu vou colocar aqui ó o policy types né para declarar agora os tipos de policy. Como eu disse, eu tenho aqui dois tipos de policy. Eu tenho o ingress e tenho o egress. O ingress são entradas, são requisições feitas de entrada. Então, eu não vou deixar bater nenhuma chamada aqui no meu pod do meu clou lá seguindo algumas regras que a gente vai estabelecer então aqui no caso como eu tô bloqueando entrada eu vou utilizar aqui o ingress se eu quisesse bloquear requisições do Nginx para fora aí seria de egress certo então vou colocar aqui o policy type como ingress e como eu estou trabalhando com ingress eu vou colocar aqui o ingress

**[04:27]** e eu vou criar uma regra baseada no from, aqui vai ser a partir, requisições vindas do meu pod lá do Ubuntu Code. Então eu vou utilizar aqui o from para estruturar aqui o meu ingress e eu vou selecionar aqui quais pods estão liberados para poder fazer essa chamada, para poder fazer essa entrada dentro do meu pod do Nginx. Então eu vou fazer essa regra baseada em que? Baseado em labels. A gente sempre vai trabalhar aqui com labels para interagir com os objetos no Kubernetes. Então, o que eu vou fazer? Vou colocar aqui o from e vou colocar aqui o podselector, certo? Vou colocar aqui, ó, pod o match labels, para a gente trabalhar baseado com as labels que eu vou ter que ter no meu pod para poder liberar o acesso.

**[05:33]** E aí eu vou botar aqui o app.co, certo? Ou seja, só vai poder fazer requisição aqui no meu Nginx, no meu pod com o NG nex quem tiver aqui com o app Coul certo E aí na beleza eu vou fechar aqui no meu pode selector no meu front né e vou colocar aqui ó eu vou definir quais as portas vão estar liberadas e também o protocolo então bota aqui o protocolo tcp e coloca aqui também o porte eu posso colocar tanto a porta como posso colocar também ó um range de porta eu posso colocar aqui a porta inicial e a porta final poderia por exemplo liberar da porta 80 até a porta sei lá, 90, 80, 81, 82, 83, por aí vai, estariam aqui liberadas, certo?

**[06:29]** Então, assim, eu vou matar esse cara aqui, vou deixar dessa forma, e agora, se eu executar aqui o comando kubectl apply-f network policy. Aqui eu estou criando a política de rede. Onde esse meu pod aqui, ele vai estar bloqueado. Se eu vir aqui agora, ele não vai achar. Por quê? Se a gente olhar aqui, cubicl get pod. Vou pegar aqui, eu tenho o meu call. Se eu vir aqui, kubectl describe pod opa, pod code se eu vir aqui, o meu pod ele não tem o que?

**[07:16]** aquela label que é o app code que é justamente a que libera o acesso ao Nginx então, dessa forma esse cara não vai funcionar Então para ele funcionar eu teria que fazer o que? Sair aqui, executar o mesmo comando de criação aqui Só que adicionando aqui a label App igual a code Executo, ele vai criar aqui de novo se eu vir aqui no describe novamente agora eu vou ter a label aqui, ap igual a curl então agora se eu vir aqui curl http dois pontos barra barra se eu colocar aqui o end next agora ele tem acesso.

**[08:07]** Por quê? Porque ele está seguindo aqui a regra do network policy. Eu posso trabalhar com seleção aqui de pods, como eu fiz aqui, e eu posso também trabalhar aqui com blocos de IP. Você vê que eu tenho aqui blocos de IP, eu tenho que eu tenho aqui, ó, blocos de IP. Eu tenho aqui, é... Deixa eu pegar aqui, ó. Eu tenho aqui também, é... Namespace Selector, que a gente vai ver também. Então, eu posso, por exemplo, colocar aqui também, um CiderBlock. Posso botar aqui informações referentes ao IP que eu quero trabalhar. Eu quero botar aqui o 10, é...0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0. poderia colocar aqui muito mais informações, certo? Então, deixa eu colocar aqui assim, beleza? Tava inventado errado. Então, eu posso colocar aqui dessa forma, através de range de IP ou pelo pod selector. Cê vai trabalhar com blocos de IP, com range de IP, quando você vai acessar, vai receber requisições externas, né? Não é comum você utilizar IP fez quando a gente fala internamente no cluster mas se você tiver que se você quiser bloquear acessos externos você pode aqui sem problema nenhum beleza então legal então agora vamos fazer o seguinte eu vou criar aqui uma outra regra só que agora baseada também na combinação de namespace vamos trabalhar com um

**[09:47]** cenário aqui mais complexo certo mas vamos fazer isso no próximo vídeo para esse vídeo aqui não ficar muito grande a ideia aqui era mostrar esse modo básico se eu por exemplo mudar aqui o cão para ser a cão dois você vai ver que ele não vai funcionar certo deixa eu pegar aqui ó dar um apply esse cara aqui ó ele vai começar a não funcionar certo então essa aqui é a idéia básica do network policy eu vou manter esse cara aqui mas vamos ver configurações mais avançadas no próximo vídeo

---

← [Network Policy - Kind com CNI](../m17-seguranca/dp06-m17-a18-network-policy-kind-com-cni.md) · [Network Policy - Policy com restrição no namespace](../m17-seguranca/dp06-m17-a20-network-policy-policy-com-restricao-no-namespace.md) →
