---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 12
titulo: "RBAC - Introdução"
duracao: "07:55"
status: transcrita
conteudo_id: 863
video_id: "4737f99c-f417-4f32-b6f8-bfec74acb5bb"
temas: []
---

# RBAC - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [Service Account - Autenticação para o Container Registry](../m17-seguranca/dp06-m17-a11-service-account-autenticacao-para-o-container.md) · [RBAC - Prática Kube-Board](../m17-seguranca/dp06-m17-a13-rbac-pratica-kube-board.md) →

## Transcrição

**[00:00]** A gente já viu bastante sobre segurança aqui com o Kubernetes. Vimos sobre Security Context, onde eu consigo especificar o usuário e grupo de usuário que vai executar ali no container, capa bits, acesso privilegiado e por aí vai. Vimos como funciona a criação de um usuário no cluster Kubernetes, como criar um CSA account para executar a sua aplicação com permissões de acesso ao cluster Kubernetes. a sua aplicação com permissões de acesso ao cluster Kubernetes. Mas, em tudo isso, além da criação desses usuários do Service Account, eu preciso também especificar os controles de acesso. O que esse Service Account vai ter acesso no Kubernetes? O que esse usuário vai ter acesso ao Kubernetes? É aí que entra o RBAC o whole based access control o controle de acesso que eu vou dar para cada um desses meus elementos usuário e service account então quando eu vou criar um usuário ou usuário de um processo eu vou utilizar o user ou o service account quando eu vou definir as permissões de acesso nessa que ele cara tem a autorização de executar algo no meu curso barat entra o r bac e quando a gente fala do r bac eu tenho alguns elementos alguns objetos que estão envolvidos nele eu tenho a roli o cluster role, eu tenho o role bind e tenho o cluster role bind.

**[01:27]** Vamos começar pelo role e pelo cluster role. O role e o cluster role, eles vão ter ali justamente as regras de acesso. Você vai criar regras de acesso. Através da role, você vai falar, cara, quem tiver acesso a essa role vai poder listar meus pods, vai poder criar deployments, vai poder alterar os meus deployments ou meus services e por aí vai. Na role, você vai criar as regras de acesso ao objeto. E na role, você vai criar essas regras especificando o namespace. criar essas regras especificando o namespace. Então quando a gente fala em permissões de acesso a objetos do Kubernetes pelo namespace, no escopo do namespace, a gente vai criar uma role. A role cria permissões de acesso aos objetos do Kubernetes baseado em namespace. Quando a gente fala em cluster role, a cluster role ele tá vinculado ao cluster Kubernetes inteiro.

**[02:29]** Então, quando eu quero determinar acesso a objetos através de um namespace, você vai criar a role. Quando você quiser botar o scope inteiro do cluster Kubernetes, você vai utilizar o cluster role. E tanto a role quanto cluster role, você vai utilizar o Cluster Holog. E tanto a Holog quanto o Cluster Holog, você vai ter que especificar alguns elementos que eu até anotei aqui para falar todos para você, para eu não esquecer. A cabecinha é meio de vento, de vez em quando eu esqueço. Mas para você entender direitinho, o que você vai especificar? Primeira coisa, você vai especificar o API Group. Lembra que eu falei lá, na hora de criar o manifesto, eu tenho que sempre colocar o API Version, colocar o grupo de API que a gente vai acessar? Exatamente. Quando você cria uma role, quando você vai criar uma regra de acesso a um objeto, você tem que especificar qual vai ser o grupo de API que essa role vai abranger, que você vai trabalhar.

**[03:25]** Porque, lembrando, que de novo eu posso ter o mesmo objeto em grupos de APIs diferentes, porque eu posso estar trabalhando com o objeto em versão beta e trabalhando com o objeto em versão final. Então, é importante você especificar o grupo de API que você vai utilizar naquele momento. Outro ponto importante, você tem que colocar o resource, qual o de API que você vai utilizar naquele momento. Outro ponto importante, você tem que colocar o resource, qual o recurso que você vai dar permissão de acesso, criação e atualização. E eu tenho aqui, aí é o mais complexo, que são os verbos. Qual é o tipo de acesso que você vai estar dando a um objeto? E aí, eu anotei todos aqui para não esquecer, você vai ter aqui o acesso de lista, onde você consegue listar os objetos. Quando você consegue dar lá um kubectl get tipo do objeto, pois é, a permissão vai estar envolvida nesse verbo de list.

**[04:18]** Tenho também o verbo get, onde você consegue dar a informação de descrição daquele objeto. Quando você vai executar um DESCRIBE ou até um GET, você tem que ter acesso ao verbo GET. Então, quando você quer dar um acesso somente à leitura, você vai liberar o LIST e o GET. Além disso, também tem o watch. O watch você consegue não só listar e visualizar um objeto, mas você consegue visualizar ele em tempo real. Você consegue executar um kubectl com um watch, com um parâmetro watch, para você visualizar aquilo em tempo real. Então, você precisa ter acesso a esse verbo também.

**[05:04]** Além disso, eu tenho o verbo de create, que aí é para criar o objeto. Eu tenho o update para poder atualizar, fazer alterações no objeto. Eu tenho o patch, onde eu consigo incluir características em um objeto já existente. É diferente do update que eu estou incluindo. E eu tenho o delete, que vai excluir um objeto. Então, quando você vai criar uma role ou um cluster role, você vai especificar todos esses atributos de permissão. O API group para especificar qual é o grupo de API que você vai estar trabalhando naquele momento, quais são os recursos que você vai dar permissão e os verbos, quais são os tipos de acesso que você vai dar àqueleão e os verbos quais são os tipos de acesso que você vai dar aquele objeto naquele grupo de api e um ponto também legal importante aqui é que você pode especificar também o ressus e nem você pode dar permissão a um objeto específico não só um tipo de objeto mas um objeto específico então posso falar cara eu quero que o usuário ou o cfc account ele tenha permissão de leitura ao meu deployment da minha aplicação webcaller cara você consegue fazer isso especificando direto pelo resource name colocando o nome lá do recurso certo então muito importante você entender a função do role e do cluster role.

**[06:27]** Você vai ter as regras de acesso que um usuário ou um service account vai ter. Bom, legal. E aí você tem essas regras, você tem o usuário, você tem o service account. Como é que eu vinculo? Como é que eu faço esse bind? Como é que eu colo essas roles no meu service account ou no meu user. É aí que entra o role bind e o cluster role bind. O role bind vai ser utilizado para você vincular uma role em um usuário, um service account ou um grupo de usuário. E o cluster role bind vai ser utilizado para você vincular um cluster role em um usuário, um service account ou um grupo de usuário. Aqui a gente vai ver como utilizar com o service account, mas no Kubernetes Administração você vai ver como fazer isso utilizando o user e também o grupo de usuário.

**[07:23]** Fechou? Então, esses conceitos são importantes que você tenha em mente. Para você entender como você vai montar essa permissão. É claro que o próximo vídeo que a gente vai fazer na prática vai ficar muito mais claro. Mas é importante você entender os papéis de cada objeto. E o que você precisa definir em cada um deles. Certo? Então, agora que a gente já falou sobre essa estrutura, vamos para a prática fazer isso aqui utilizando os manifestos e eu tenho aqui um exemplo iradíssimo que eu tenho certeza que você vai curtir.

---

← [Service Account - Autenticação para o Container Registry](../m17-seguranca/dp06-m17-a11-service-account-autenticacao-para-o-container.md) · [RBAC - Prática Kube-Board](../m17-seguranca/dp06-m17-a13-rbac-pratica-kube-board.md) →
