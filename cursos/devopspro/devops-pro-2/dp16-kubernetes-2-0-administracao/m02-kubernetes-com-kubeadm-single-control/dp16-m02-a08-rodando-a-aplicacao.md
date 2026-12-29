---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Administração"
modulo: "Kubernetes com Kubeadm - Single Control Plane"
aula: 8
titulo: "Rodando a aplicação"
duracao: "05:56"
status: transcrita
conteudo_id: 1087
video_id: "a8f709e6-fdde-47af-af25-d4ff396c8d59"
temas: []
---

# Rodando a aplicação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Administração](../dp16-kubernetes-2-0-administracao.md) › [Kubernetes com Kubeadm - Single Control Plane](dp16-m02-kubernetes-com-kubeadm-single-control.md)

← [Joins dos Worker Nodes](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a07-joins-dos-worker-nodes.md) · [Diretório /etc/kubernetes](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a09-diretorio-etc-kubernetes.md) →

## Transcrição

**[00:00]** Agora que eu tenho o meu cluster Kubernetes funcionando aqui, o que eu vou fazer? Eu vou testar. Eu vou fazer aqui o deploy de um Nginx simples, utilizando aqui um service também expondo a aplicação, o Nginx. Mas eu vou executar isso da minha máquina local. Não vou executar aqui do servidor. Vou configurar o kubectl na minha máquina local. Para fazer essa configuração, eu preciso do arquivo de configuração do Kubectl, o kubiconfig, que está aqui, vou pegar aqui, cat, vai estar aqui no diretório .kub, na minha pasta home, o arquivo config. E aí, esse cara aqui tem todas as configurações do cluster Kubernetes. Então, eu vou copiar ele aqui, do API version em diante. E é importante pegar aqui tudo, porque esse dado aqui são os dados de chave e de certificado. Então, é importante copiar aqui. E eu vou colocar esse cara aqui no meu kubiconfig. Então, eu vou aqui na minha máquina local, o .kubiconfig aqui também.

**[01:12]** E aí no caso aqui, ele vai ter aqui uma configuração, que é a minha máquina local, deixa eu abrir aqui de novo, beleza? Aqui ele vai ter essa configuração aqui, ó, de um cluster que eu já estava utilizando, mas não tem problema, eu vou colar aqui e aí, beleza, né, eu vou adicionar aqui sem problema nenhum, no caso aqui ele copiou errado, eu vou fazer aqui o seguinte deixa eu pegar aqui novamente vamos ver se ele vai copiar aqui corretamente cadê aqui ó API version eu poderia pegar o arquivo aqui também e fazer uma cópia via rede ou algo do tipo mas vamos ver se vai funcionar senão eu pego aqui de outra forma. Deixa eu abrir aqui de novo.

**[02:05]** Cadê? Vamos lá. Está abrindo aqui o meu VS Code. Poderia abrir com o VIN também, sem problema nenhum. Beleza. Opa, vamos lá. Ok, vamos colar aqui. Agora foi. Então, ele agora botou as configurações aqui, mas se você olhar, eu estou utilizando o IP privado. Se eu tentar aqui o IP privado da minha máquina, que está lá, que faz parte do Cluster Kubernetes, eu não vou conseguir fazer o acesso, porque é o IP privado. Então, eu só vou alterar aqui para o IP público. Deixa eu pegar aqui o IP público da máquina, vou copiar aqui só vou alterar aqui para o IP público deixa eu pegar aqui ó o IP público da máquina vou copiar aqui e vou colar se você quiser entender mais sobre essa estrutura aqui do config tem lá no kubernetes aplicações quando eu falo sobre configurações e sobre contexto então assistir lá que é importante então aqui ó beleza eu tenho aqui o meu server configurado se eu executar agora aqui da minha máquina local kubectl get nodes Opa kubectl get nodes tá lá ó eu consigo acessar então vamos testar esse cara aqui eu já tenho aqui um arquivo de depoimento e de service criado eu vou deixar aí disponível para você também junto com a documentação então vou abrir aqui o meu vs code certo e eu vou criar aqui o meu arquivo de prova de a põe mente. E amor certo aqui dessa forma vou colar

**[03:51]** aqui mas basicamente aqui eu tô fazendo depoide um enginex certo eu só vou mudar aqui para Node porte e vou colocar aqui o Node vou nem botar aqui um Node port fixo, vou deixar aqui dessa forma e aí vou executar aqui na o kubectl apply-f deployment. Se você tiver dúvidas sobre esses componentes deployment, pod, service, Kubernetes aplicações, eu recomendo fortemente que você, antes de assistir as aulas aqui do Kubernetes Administração, assista as aulas do Kubernetes Aplicações, beleza? Então, aqui, vamos ver aqui se está funcionando. kubectl get pod.

**[04:37]** Está lá, rodando. E aí, como é que eu faço para acessar esse cara? Eu vou executar aqui kubectl get service. Aqui, ele vai mostrar o service com a porta do node port que eu ele tá trabalhando de novo tem dúvida sobre isso kubernetes aplicações então agora eu vou pegar aqui vou pegar aqui o ip no caso vou pegar o IP do Worker Note que eu liberei lá no meu ambiente, certo? liberei lá no firewall, então agora eu vou acessar aqui, qual é mesmo o nome, o número da porta? 873 vou pegar aqui essa porta que vou colar E aí beleza lá funcionou aqui o meu deployment então agora a gente tem o cluster kubernetes 100% operacional mas agora que a gente conseguiu montar aqui o que eu sou kubernetes deixa eu mostrar para você aqui algumas configurações importantes que acontecem por debaixo dos panos algo que você vai utilizar aqui para manutenção do cluster kubernetes e também aqui alguns serviços que estão rodando aqui no cluster vamos ver isso no próximo vídeo

---

← [Joins dos Worker Nodes](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a07-joins-dos-worker-nodes.md) · [Diretório /etc/kubernetes](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a09-diretorio-etc-kubernetes.md) →
