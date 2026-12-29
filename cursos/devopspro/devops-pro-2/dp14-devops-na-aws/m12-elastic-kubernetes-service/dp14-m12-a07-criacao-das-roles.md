---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Elastic Kubernetes Service"
aula: 7
titulo: "Criação das Roles"
duracao: "05:15"
status: transcrita
conteudo_id: 1012
video_id: "bd62e6bc-4d85-4e3f-bdf3-c9383d7d0c78"
temas: []
---

# Criação das Roles

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Elastic Kubernetes Service](dp14-m12-elastic-kubernetes-service.md)

← [Criação da Rede para o EKS](../m12-elastic-kubernetes-service/dp14-m12-a06-criacao-da-rede-para-o-eks.md) · [Arquivos Roles EKS](../m12-elastic-kubernetes-service/dp14-m12-a08-arquivos-roles-eks.md) →

## Transcrição

**[00:00]** Bom, então aqui a gente já criou a nossa VPC, toda a parte de rede já está pronta, e agora eu tenho que criar as roles para o meu EKS, a role para o EKS e a role para o Worker Node. E para criar uma role, eu já falei antes, nós vamos utilizar o IAM, o Identity and Access Manager. Então aqui eu vou criar um arquivo a mais, deixa eu botar aqui IAM, você vê que eu estou separando aqui o meu código Terraform em relação às funcionalidades, aos componentes que eu estou criando, IAM, Network, Providers, Variables, se eu quiser colocar Output eu vou criar um arquivo de Output. Tudo isso para organizar o projeto e organizar o código.

**[00:47]** Então aqui eu vou colocar as minhas roles e vincular as policies, as permissões adequadas de cada role e de cada... em relação a cada policy. Lembrando que eu tenho que criar duas roles. A do EKS e do Worker Node. Eu não vou entrar aqui a fundo em relação a criação de role e policies, porque eu já falei lá atrás a gente criou lá com a interface web. Aqui eu vou criar as roles e vou criar as policies e vincular na minha role. Então, aqui no caso eu vou fazer o seguinte, eu tenho um bloco aqui já da criação da role pro EKS, eu vou colocar esse cara aqui e eu vou disponibilizar esse código todo aí pra você, certo? Porque ele tem aqui a estrutura de JSON e tal, se errar, a gente acaba fazendo errado.

**[01:41]** Então, todo o código, eu vou, dessa parte, eu vou disponibilizar para você aqui embaixo, beleza? Então aqui eu tenho a role, que eu vou utilizar para o EKS, e aqui eu nomeei ele como aula EKS Master Role. E aí eu vou definir aqui o JSON, que eu vou trabalhar com o serviço do EKS e a ação vai ser assumir roles. Aqui é a estrutura para a gente trabalhar. Beleza. Então, legal. Fiz isso aqui. Agora, eu vou pegar a policy que eu preciso vincular essa role e vou colocar aqui. De novo, esse cara vai estar disponível o arquivo aí embaixo para você. Certo? Como eu tenho que colocar o nome de novo, esse cara ele vai estar disponível o arquivo aí embaixo para você, certo?

**[02:27]** Como tem que colocar o nome aqui completo, eu vou deixar aqui dessa forma, e aí aqui eu estou colocando uma policy já existente, que é o Amazon EKS Cluster Policy, que é o que tem que estar aqui nessa role pro EKS, tudo isso tem na documentação do EKS, e aqui eu vou pegar agora a criação da role pro meu worker node, ou pro meu node group. E aí eu vou pegar aqui e vou criar aqui essa role, basicamente utilizando aqui o mesmo JSON, certo? E aqui no caso vai ser com EC2, o serviço que eu vou utilizar, porque EC2 porque são as máquinas virtuais, e aqui as três policies que eu vou trabalhar o Amazon EKS Worker Node Policy, o Amazon EKS CNI Policy e o Amazon EC2 Container Registry Read-On.

**[03:27]** Esse cara aqui é para você trabalhar integrado com o SR, o Container Registry. Então, beleza. Defini aqui os meus IAMs. Então, beleza. Defini aqui as minhas roles e as policies. Lembrando que vai estar aí embaixo também o arquivo. E aí, agora eu vou fazer aqui o seguinte. Vou executar terraform apply. Vou executar aqui. E aí, ele vai mostrar aqui pra mim todo o plano de execução. No caso, eu já criei aqui a VPC. Ele vai criar só as minhas roles. E também as policies e vai vincular lá para mim.

**[04:13]** Aqui, beleza. Seis recursos. Dom Yes. Ele vai criar ali para mim. Esse cara é mais rápido. Rapidinho. Se eu vir aqui no meu dashboard. No caso, já estava aqui no IAM, mas eu posso vir aqui ó, IAM e ele vai mostrar aqui pra mim, ó eu tenho aqui 12 roles, se eu vir aqui, role, aqui ó as duas roles que eu acabei de criar inclusive eu tenho aqui várias roles aqui que eu já utilizei, deveria até já estar deletando esses caras, mas não tem problema. O objetivo aqui de criar as minhas roles e vincular aqui as policies corretas já foram feitas. Então, agora o que eu vou fazer? Já tenho a VPC criada, tenho aqui também as minhas roles e as policies definidas, agora eu vou criar o cluster Kubernetes utilizando o EKS. Então, bora lá!

---

← [Criação da Rede para o EKS](../m12-elastic-kubernetes-service/dp14-m12-a06-criacao-da-rede-para-o-eks.md) · [Arquivos Roles EKS](../m12-elastic-kubernetes-service/dp14-m12-a08-arquivos-roles-eks.md) →
