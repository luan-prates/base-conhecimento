---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Namespaces"
aula: 3
titulo: "Trabalhando com namespaces"
duracao: "05:35"
status: transcrita
conteudo_id: 17832
video_id: "08b02c22-5048-4d05-b727-e4bf23e641eb"
temas: []
---

# Trabalhando com namespaces

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Namespaces](f423-m07-namespaces.md)

← [Criando e Removendo namespaces](../m07-namespaces/f423-m07-a02-criando-e-removendo-namespaces.md)

## Transcrição

**[00:00]** Falando aqui sobre o Namespace, o que a gente vai fazer agora? Eu vou criar aqui dentro de K8S, por exemplo, um dev. Podia ser um dev, um monitoramento, um prod, onde a gente separa aí os nossos ambientes. Então, copio para cá. Beleza? Vou copiar aqui meu deployment, meu service e meu HPA. Então, vou trazer neles aqui e colar aqui. Beleza. O que eu vou mudar nesses carinhas aqui? Eu vou definir neles o Namespace. Então, Namespace, dev. Beleza? Então, todos agora estão com o namespace declarado no próprio arquivo. Maravilha. Então agora eu vou criar esses arquivos aqui. Deixa eu copiar aqui o caminho relativo da pastinha. Não precisa pesquisar no namespace nem nada. Então, kubectl apply.

**[00:51]** Menos F. E aplica aqui o nosso carinha. Beleza? Esse aqui está uncharted porque ele já foi criado. Então, kubectl get. NS. Nós temos aqui o nosso dev. Beleza? Kubectl. get, por exemplo, pods. Eu posso pegar também get all e pegar todos os recursos de um namespace também. Então, get pods, por exemplo, nosso dev. Menos n, dev. Aqui. Agora eu vou pegar aquilo do nosso... Os pods estão sendo criados ali, mas é questão dos pods em si, da aplicação em si, que voltou alguma coisinha, um config, enfim. Nossos configs ali. Se eu quiser ver meus services deste namespace só, get svc. Services. Está aqui.

**[01:44]** O nosso load balancer está sendo criado. E maravilha. Então, a gente conseguiu separar as nossas aplicações. Só para demonstrar aqui. Se eu quiser ver todos os recursos. kubectl get all. Menos n. Do nosso namespace dev. Está aqui. Ele mostra todos os pods. Nossos services. Então, está tudo aqui. Nossos pods estão up to date. Ready. Nenhum está ready ainda. Os replicasets criados. Está aqui o nosso HPA. Tudo bonitinho aqui. Beleza. Então, veja que eu consigo listar todos os recursos que eu tenho dentro de um namespace. Beleza? Então perceba que a gente pode separar nossas aplicações por namespace. Posso remover um namespace inteiro com todos os recursos dentro dele.

**[02:33]** Então, a gente tem um nível de organização muito melhor. Algo legal que vale ressaltar aqui é esse aqui. Por exemplo. Hoje a gente tem dois services. Um que está no nosso namespace default, que é este daqui, e o outro que está no nosso namespace dev. Beleza, e como que eu conseguiria fazer essas aplicações comunicarem entre si? Uma forma de fazer isso é muito legal, é você simplesmente, a gente teria ali acima de toda essa topologia o nosso ingress, que a gente vai ver isso depois. E o ingress rotearia. Então, por exemplo, cada service teria, no final das contas, um domínio ou subdomínio que bateria nele. Mas a gente consegue fazer uma comunicação interna dentro da própria rede, dentro do próprio network do Kubernetes.

**[03:20]** E a mesma configuração que eu trabalho aqui agora, ela vai funcionar em qualquer nuvem. Então, por exemplo, como que essa minha aplicação aqui, esse meu deployment, que está aqui dentro de dev, Ele consegue acessar esse service aqui, para acessar o nosso deployment, ou seja, Eu consigo acessar este service daqui, que está no default, Para acessar no final dos contos essa aplicação. Por que eu não vou acessar essa aplicação? Pode, porque ele pode ter vários pods. Eu vou acessar um service que ele roteia para os pods desse cara aqui. Então, como que eu acesso esse cara aqui? O nome dele é este, beleza? Então, no final, se eu quiser acessar, eu vou bater em nome do serviço. O nome do serviço.

**[04:08]** .namespace do serviço, então namespace do svc, .svc, que no caso eu estou pegando o próprio service aqui, certo? Então eu estou pegando o próprio service, então svc, se eu estivesse pegando recurso eu colocaria aqui, e aqui eu coloco .cluster.local. Então o que muda é só isso daqui, basicamente. Então como que eu acessaria este cara daqui? Lá daquele outro namespace, por exemplo, eu quero fazer essa aplicação aqui, comunicar com essa daqui, então eu colocaria agora no final das contas, duplica aqui, o nome do serviço, qual o namespace que ele está, default .svc, .cluster.local. E se eu quiser fazer o papel inverso, ou seja, essa aplicação aqui conversar com essa daqui, internamente sem sair da rede do Kubernetes, aí seria a mesma ideia, deixa eu copiar aqui, então o nome do serviço, qual que é o nome do serviço aí, Eu deixei o mesmo nome. Ele poderia ser outro nome. Tanto faz.

**[05:15]** Então o nome do serviço. Qual que é o namespace dele? Dev. SVC. Cluster. Ponto local. Apenas isso. Então você poderia fazer um HTTP ali. HTTP. E fazer a chamada para essa aplicação. Isso aqui vai funcionar super bem.

---

← [Criando e Removendo namespaces](../m07-namespaces/f423-m07-a02-criando-e-removendo-namespaces.md)
