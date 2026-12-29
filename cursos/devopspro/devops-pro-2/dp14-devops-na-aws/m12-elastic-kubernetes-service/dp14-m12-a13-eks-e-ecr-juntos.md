---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Elastic Kubernetes Service"
aula: 13
titulo: "EKS e ECR Juntos"
duracao: "06:42"
status: transcrita
conteudo_id: 1018
video_id: "9208b93c-1a0c-4908-8d70-9201db9562b2"
temas: []
---

# EKS e ECR Juntos

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Elastic Kubernetes Service](dp14-m12-elastic-kubernetes-service.md)

← [Terraform Módulo EKS](../m12-elastic-kubernetes-service/dp14-m12-a12-terraform-modulo-eks.md) · [Introdução](../m13-relational-database-service/dp14-m13-a01-introducao.md) →

## Transcrição

**[00:00]** Então vamos lá, vamos agora criar o eu acho que container registry para armazenar a minha imagem e trabalhar aqui em conjunto com o Kubernetes. Já que eu estou trabalhando com a AWS, eu quero trabalhar com todo o ecossistema da AWS. Então para isso, vou abrir aqui o meu VS Code de novo e eu vou fazer o seguinte, eu vou abrir aqui a documentação de novo da AWS aqui do meu provider e eu vou procurar o SR vamos lá beleza vou colocar aqui em documentação botar aqui ó é ser para gente criar aqui o meu repositório então Então, eu vou procurar aqui.

**[00:46]** Elastic Container Raster. Eu tenho aqui o AWS ECR Repository. E aí, eu posso vir aqui e copiar essa estrutura aqui mesmo. Certo? Criar aqui um novo arquivo. ECR.tf, colocar aqui e subir esse cara. Vou botar aqui aula underscore sr, vou colocar aqui aula sr, certo? E a gente vai criar esse cara aqui. Pô, Fabio, isso é tão simples quanto isso? Cara, é tão simples quanto isso. Executo aqui, terraform apply e aí ele vai criar aqui pra mim. Deixa ele verificar ali o plano de execução. No caso, ele só vai criar ali o meu SR.

**[01:40]** Beleza. Vai tá criando. Vamos lá. Ok. Então então aqui eu dou um yes e aí beleza rapidinho você vê que é rapidinho a criação se eu vir aqui agora no meu painel e procurar aqui s ESR. Aqui, eu acho que container registry. Vamos lá. Olha lá, tem aqui o meu repositório. Agora, eu vou fazer o seguinte. Eu vou subir aqui uma imagem. Eu vou subir uma imagem do Nginx mesmo. Só para mostrar para você como fazer. Então, eu vou abrir aqui. Vou vir aqui em View Push Comments. Igual a gente fez na aula de SR, no capítulo de SR, vou copiar aqui e vou executar aqui na minha máquina, certo?

**[02:36]** Para ele autenticar. Vamos lá, beleza, autenticou. E agora eu vou executar aqui o Docker Pool Nginx. Vou baixar aqui o docker pool nginx. Vou baixar aqui o nginx. Aí beleza, vai baixar aqui a imagem para mim. E agora eu vou mudar aqui o nome. Vou executar aqui o docker tag para poder alterar o nome, depois subir lá para o repositório e a gente vai utilizar. Deixa eu agora executar aqui o docker tag botando aqui o nginx e aqui eu vou pegar justamente aqui o nome do meu repositório o namespace e o nome do repositório aqui no caso só vou botar uma tag v1 beleza, e vou executar aqui o docker push para subir aqui a imagem, ele vai subir aqui a imagem lá para o repositório deixa ele terminar beleza está aqui subindo a última parte, se a gente olhar aqui, daqui a pouquinho, já vai ter aqui a minha imagem.

**[03:49]** Ainda está subindo. Ela já foi. Se eu atualizar aqui, vamos ver. Está aqui a imagem criada. Agora, o que eu posso fazer? Eu vou vir aqui. Vou pegar aqui o meu arquivo de deployment, que eu vou deixar disponível aí para você também, e vou alterar aqui a imagem. Ao invés de utilizar aqui o Nginx, vou utilizar aqui o repositório que eu criei. Fabrício, não preciso especificar nada, nenhuma permissão e tudo mais? Não, por quê? Porque a role do meu worker node, que está sendo utilizada aqui nos meus node groups, que foi determinada ali no node group, ela já tem essa permissão. Então você vê que a role te ajuda nisso, dá o permissionamento ali para os recursos que você precisa da AWS agora eu posso vir aqui ó clube CTL a pai menos f deploy aplico ele vai criar aqui ó criou o deploy seu ver aqui clube CTL get all ele já tá criando aqui já deve estar em execução ela já tá em execução enquanto ele tá regist DNS e tudo mais, eu posso mostrar aqui para você, eu venho aqui em IAM, e aí você vai ver aqui na role do worker node, do node group, que eu tenho aqui a permissão de acesso ao container resto até acesso somente leitura claro aqui eu tenho acesso a qualquer SR você pode refinar aqui e dá permissão só para um específico caso você queira

**[05:36]** só o SR que a gente criou aqui sem problema nenhum agora que que eu vou fazer? Vou pegar aqui. Deixa eu abrir aqui o browser. Opa. Beleza. Coloco aqui. E aqui ele ainda está com problema de DNS. Ele ainda não está acessando. Mas daqui a pouquinho ele vai fazer. Vou dar mais um tempo aqui. Aqui, consegui acessar, e aí eu posso utilizar aqui o repositório conectado aqui ao meu cluster Kubernetes, certo? Então agora você conseguiu montar aí uma solução completa de Kubernetes junto com o repositório utilizando o EKS e o SR.

**[06:24]** Agora, é importante vir aqui e destruir isso tudo. Utilizando aqui o Terraform Destroy, eu vou botar aqui já o auto approve e ele vai destruir aqui tudo para mim, certo? Então, vamos agora para o próximo capítulo.

---

← [Terraform Módulo EKS](../m12-elastic-kubernetes-service/dp14-m12-a12-terraform-modulo-eks.md) · [Introdução](../m13-relational-database-service/dp14-m13-a01-introducao.md) →
