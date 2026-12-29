---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Estado no Terraform"
aula: 1
titulo: "Introdução"
duracao: "02:56"
status: transcrita
conteudo_id: 277
video_id: "d570b208-17b3-4ed0-a3fd-169ce0a4471f"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Estado no Terraform](dp12-m10-estado-no-terraform.md)

← [Seu módulo no Terraform Registry](../m09-terraform-modules/dp12-m09-a07-seu-modulo-no-terraform-registry.md) · [Terraform state list](../m10-estado-no-terraform/dp12-m10-a02-terraform-state-list.md) →

## Transcrição

**[00:00]** Você já aprendeu a desenvolver módulos no Terraform, já conseguiu fazer bastante coisa em relação à infraestrutura como código. E agora eu quero voltar um pouquinho no conceito que eu já falei com você antes, que é o gerenciamento de estado do Terraform. Vamos falar um pouquinho mais e aprofundar nesse assunto, que é muito importante quando a gente fala de infraestrutura como código, quando a gente fala de terraform, certo? Então, revisando um pouquinho em questão do gerenciamento de estado no terraform, como é que funciona? Como é que eu falei que funciona o gerenciamento de estado do terraform? Quando eu crio ali o meu projeto, quando eu aplico para pegar a infraestrutura que eu declarei ali o meu projeto, quando eu aplico para pegar a infraestrutura que eu declarei com o meu projeto Terraform, utilizando o código, e aplico lá no meu Cloud Provider, assim que é encerrado ali a criação dos resources, de todos os elementos, é criado um arquivo TF State que fica lá no meu diretório.

**[01:07]** state que fica lá no meu diretório na aquele arquivo ele tem todos os estados todos os elementos que foram criados na minha infraestrutura não é fazendo um deparar ali com que existe no cloud provider para quê para que caso eu altere alguma coisa no meu projeto caso eu inclua recursos caso eu remova recursos ele compara com esse estado e depois ele vai lá e aplica para que fique igual. E junto com o Terraform e o TF State, eu tenho também o TF State Backup, que é o estado anterior. Então, a partir daí, a gente vai começar agora a aprofundar nesse assunto, onde eu vou te mostrar como você vai listar o estado do projeto, como você vai ver os valores dos recursos que foram criados, como é que você vai montar um diagrama utilizando uma interface para você visualizar melhor os estados do seu projeto Terraform, como remover um recurso do seu projeto, como importar recursos existentes, como pegar um recurso que já existe no seu Cloud Provider e trazer para o seu projeto Terraform. E além disso, como armazenar o estado de forma remota, porque como a gente viu né trabalhar com terraform por enquanto nós estamos trabalhando com arquivos locais então a gente vai parar de fazer isso certo então vamos lá a primeira coisa que você tem que entender o seguinte não dá para você ficar ali pegando o arquivo tfstate e alterando diretamente na você não é legal você isso. Então vou mostrar aqui alguns comandos

**[02:49]** para você interagir com o estado do Terraform e fazer todas essas alterações que eu falei

---

← [Seu módulo no Terraform Registry](../m09-terraform-modules/dp12-m09-a07-seu-modulo-no-terraform-registry.md) · [Terraform state list](../m10-estado-no-terraform/dp12-m10-a02-terraform-state-list.md) →
