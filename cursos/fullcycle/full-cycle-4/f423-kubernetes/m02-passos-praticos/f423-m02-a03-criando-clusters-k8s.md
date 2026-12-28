---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Passos práticos"
aula: 3
titulo: "Criando Clusters K8S"
duracao: "05:11"
status: transcrita
conteudo_id: 17805
video_id: "b1e599f1-77ae-4a4b-9f2b-2b585255f64c"
temas: []
---

# Criando Clusters K8S

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Passos práticos](f423-m02-passos-praticos.md)

← [O Famoso KUBECTL](../m02-passos-praticos/f423-m02-a02-o-famoso-kubectl.md) · [Control Plane e Workers](../m02-passos-praticos/f423-m02-a04-control-plane-e-workers.md) →

## Transcrição

**[00:00]** Então agora vamos na prática criar nosso primeiro cluster. Como eu disse, se você quiser utilizar, por exemplo, a GCP, a AWS, criar um cluster para ver na prática como funciona, você pode criar lá, mas você pode, e eu recomendo que você crie local para que você consiga testar, ter mais liberdade, ter a chance de errar sem ter nenhum custo. Beleza. Então eu estou aqui no meu VS Code aberto. Não precisa necessariamente ser o VS Code, você pode utilizar qualquer editor que queira. Por enquanto não precisa nem de editor, na realidade você pode utilizar o próprio terminal ali para fazer o que quiser, se utilizar no nano, enfim. Então, uma vez que eu tenho o kind instalado, tenho o kubectl, tenho tudo o que eu preciso aqui para o nosso laboratório, você pode dar aqui o comando kubectl, então kubectl, para ver se ele está funcionando. Está funcionando.

**[00:50]** E aqui eu rodo o kind, kind version, só para ver aqui, é importante você ter um kind bem atualizado, na versão mais recente. E agora, então, eu posso criar o nosso primeiro cluster. Então, kind, create, cluster. Essa que é a forma mais simples de criar um cluster. Então ele já criou um cluster de forma não declarativa e você já conecta neste cluster. Então se você abrir a sua interface do Docker, você vai ver que ele criou um cluster. Então perceba que ele utilizou essa imagem aqui para criar o cluster, conseguir gerenciá-lo ali dentro e basta simplesmente aguardar. Pronto, meu cluster criado. Aqui para você ver... as informações e esse carinha aqui, vou abrir minha interface do Docker, embora essa parte seja opcional só para mostrar, então tem aqui alguns projetos que eu tenho, é um outro que eu tinha rodando o Istio, outra ferramenta incrível que você pode trabalhar com o Docker aqui para self-smasher, mas não é assunto desse tipo de treinamento, enfim, está aqui o nosso kind control plane, ele criou esse carinha para gente, beleza, essa que é uma das formas, eu vou deletar ele, então se eu quiser deletar, simplesmente um delete cluster, vai dar até esse cluster que eu já estou conectado.

**[02:02]** Antes disso, se você quiser rodar aqui ó, kubectl get pods, você vai ver que não tem nenhum pod, então get nodes, kubectl get nodes, para mostrar todos os nodes, todas as boas que a gente tem aqui, veja que tem apenas um único carinha aqui, tem um control plane, etc. A gente vai entender esses conceitos ainda, tem uns conceitos aqui que ainda estão um pouco mistificados. Beleza. Então, se eu quiser deletar, então, kubectl delete cluster. E ele vai deletar este carinha, não kubectl, kind, kind delete cluster. Lembrando que o kind você vai utilizar ele poucas vezes. Então, ele deletou aqui o nosso node. Então, se eu quiser, por exemplo, fazer de forma declarativa, eu posso ir aqui, eu vou criar um arquivo .yaml chamado kind.yaml. Lembrando que isso aqui é opcional.

**[02:55]** E aqui eu vou criar a... Isso aqui é até uma declaração de objetos do Kubernetes. Mais ou menos é dessa forma. A declaração em YAML é dessa forma. Então eu passo o tipo, é um cluster que eu vou criar. Vou passar com o API version, que é a versão do próprio kind. Vou declarar aqui o node, vou criar um control plane, A Emagish vai falar sobre isso, e dois workers. Então basicamente é isso. Então como que eu faço para aplicar esse arquivo aqui? Para fazer a criação do meu node. No meu cluster, de acordo com essa especificação desse arquivo. Então, kubectl create, mesmo como a gente já fez antes, create cluster. Porém, agora eu posso passar mais parâmetros. Então, para a RAM eu faço um nome, chamar de fc, cluster, de full-cycle cluster.

**[03:45]** E aqui eu passo menos config, passando o nosso arquivo kind.yaml, kind.yaml. Apenas isso. E agora, a nossa kubectl, sempre com isso. É kind. Kind. E pronto. Agora ele vai criar o nosso cluster. Veja que ele vai criar o nosso cluster aqui. O cycle cluster. De acordo com as especificações que eu deixei nesse nosso arquivo yaml. E eu vou trabalhar com esse arquivo aqui. Para a gente seguir bem de forma declarativa. Ok. Vou abrir até a minha interface do bloco aqui. Lembrando que isso aqui é opcional. Você vai ver aqui. Olha só. Ele está criando aqui o nosso control plane. E já criou aqui dois workers. Ele criou de forma mais robusta. Está criando.

**[04:33]** Agora ele está juntando aqueles workers ao meu control plane. Lembrando que depois eu vou mostrar esses conceitos, não se preocupe. O importante é que está tudo funcionando. Agora só roda aqui o nosso comando kubectl get nodes. Está aqui. Perfeito. Então tem o nosso control plane. E eu tenho dois workers aqui rodando. Maravilha. Lembrando que não precisa de tudo isso. Um worker estava mais do que suficiente para a gente trabalhar. Lembrando que dessa forma ele acaba por fim utilizando mais recursos computacionais. Então se você tiver uma máquina um pouco mais limitada, pode dar uma travada. Se você quiser trabalhar apenas com um worker, pode trabalhar sem problema. Dá licença a esse cara aqui e cria de novo e está tudo certo. Beleza?

---

← [O Famoso KUBECTL](../m02-passos-praticos/f423-m02-a02-o-famoso-kubectl.md) · [Control Plane e Workers](../m02-passos-praticos/f423-m02-a04-control-plane-e-workers.md) →
