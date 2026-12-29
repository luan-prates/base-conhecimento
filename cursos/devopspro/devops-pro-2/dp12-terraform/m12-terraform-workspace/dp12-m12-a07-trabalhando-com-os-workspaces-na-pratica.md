---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Terraform Workspace"
aula: 7
titulo: "Trabalhando com os workspaces na prática"
duracao: "10:25"
status: transcrita
conteudo_id: 302
video_id: "780db7b6-ff83-4592-b1f8-ce68d14a97d5"
temas: []
---

# Trabalhando com os workspaces na prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Terraform Workspace](dp12-m12-terraform-workspace.md)

← [Workspace delete](../m12-terraform-workspace/dp12-m12-a06-workspace-delete.md) · [Criando sua infra com Workspaces](../m13-momento-hands-on-04/dp12-m13-a01-criando-sua-infra-com-workspaces.md) →

## Conteúdo

```text
resource "local_file" "arquivo" {
  content  = var.conteudo
  filename = var.nome_arquivo
}

variable "conteudo" {
  type        = string
  description = "Conteúdo do arquivo"
}

variable "nome_arquivo" {
  type        = string
  description = "Conteúdo do arquivo"
}
```

## Transcrição

**[00:00]** E aí, como é que funciona aqui na prática quando eu estou criando aqui o meu exemplo? Eu vou fazer o seguinte. Eu vou pegar aqui o meu projeto, que eu acabei de criar aqui. E eu vou fazer o seguinte. Eu vou criar aqui alguns ambientes. Eu já tenho os ambientes criados. Já tenho aqui as variables. E eu vou fazer o seguinte aqui. Eu vou criar o meu desenvolvimento.tfvars. Desenvolvimento.tfvars. E agora eu vou colocar aqui as minhas variáveis conteúdo e o nome do arquivo conteúdo vou colocar aqui na o meu ambiente de desenvolvimento certo colocar aqui ambiente desenvolvimento e aqui eu vou botar o nome do arquivo nome do arquivo vai ser arquivo desenvolve dizendo ponto txt arquivo desenho ponto txt e aqui deixa eu ver aqui vou criar mais dois arquivos vou fazer um copy and paste aqui para ficar mais fácil e eu vou colocar aqui homologação certo e aqui vai ser produção. Beleza? Desenvolvimento, homologação e

**[01:47]** produção. Agora, deixa eu só pegar aqui, ó, homologação, vou botar aqui homologação, vou botar aqui homolog, salvar aqui meus arquivos e produção,ê produção homologação produção produção produção e aqui prod certo agora eu vou fazer o seguinte eu vou vir aqui certo e vou executar esse cara vou executar que cada um deles deixa eu pegar aqui primeiro eu vou executar o de homolog ou melhor terraform workspace desenvolvimento vou executar terraform init terraform apply passando aqui o varfile passando ali o meu seu desenvolvimento.tfvars executa agora sim né agora sim beleza yes aí criou o recurso para mim

**[03:33]** vamos dar uma olhada no que ele fez não quero você quero você aqui ó arquivo de desenvolvimento então agora eu criei a minha infraestrutura o meu recurso aqui o meu arquivo do ambiente de desenvolvimento passando as variáveis de desenvolvimento passando ali o meu arquivo tf vars de desenvolvimento agora eu quero fazer o seguinte mesma coisa fazendo aqui o terraform workspace select só que agora para homologação beleza mudei e agora mesma coisa terraform apply só que agora homologação.tf vars executo yes beleza dum clr dum ls aqui ó eu tenho aqui também o arquivo homolog se eu vir aqui no vs code ta la o arquivo homolog ambiente de homologação e a mesma coisa eu faço na no meu workspace para produção. Mudo aqui para produção, vou botar aqui também homologação, vou utilizar produção, certo? Yes, tá lá, dou um CREA, aqui produção, homologação e desenvolvimento.

**[05:06]** Consegui aqui criar os meus dois ambientes. Mas eu posso melhorar isso aqui. Eu defini aqui o meu ambiente, botei aqui os meus ambientes e a nomenclatura, baseado no parâmetro de arquivo. Eu coloquei lá no meu staff VAS, o arquivo desenvolvimento, o nome do arquivo, o conteúdo, baseado tudo em parâmetro. Mas eu posso fazer o seguinte, eu posso variar alguns elementos no meu projeto Terraform baseado no nome do meu ambiente, no nome do meu workspace. Dessa forma aqui, eu no nome do meu workspace. Dessa forma aqui, eu tenho aqui o meu main.tf e agora o meu filename, ao invés de receber aqui pela variável, eu vou fazer o seguinte, eu vou matar esse nome do arquivo, porque eu não quero mais passar ele manualmente ali por variable e eu vou agora trabalhar com o nome do meu arquivo baseado no workspace que eu estou dessa forma aqui, eu venho aqui e boto, ó, arquivo traço, e aí eu vou utilizar aqui o terraform ponto workspace certo? Terraform workspace .txt Dessa forma, eu não preciso mais passar o nome do meu arquivo baseado aqui no meu ambiente manualmente. Não, ele vai pegar o nome do meu workspace e vai concatenar no nome do meu arquivo então isso aqui ó eu posso matar posso matar esse carinha posso matar esse carinha aqui e rodar ele de boa deixa eu pegar ele aqui certo pegar ele aqui e aplicar aqui o meu o meu main certo

**[07:53]** Terraform workspace list, aqui no caso eu estouologue desenho ou fazer o seguinte vou mudar aqui o space select eu vou botar aqui homologação, vou dar um clear, terraform apply passando aqui o var file homologação.tfvars ele vai mudar vai mudar aqui porque estou mudando o arquivo do yes aqui já não é mais homolog passa a ser homologação e aqui o meu select também muda de homologação para desenvolvimento.tf.works e as cria aqui desenvolvimento, homologação e produção então agora eu diminuí aqui a quantidade de parâmetros que eu passo e eu pego aqui o nome direto aqui pelo terraform workspace eu posso adicionar uma tag toda vez que eu estou executando ali a criação de um recurso direto aqui pelo Terraform Workspace. Eu posso adicionar uma tag.

**[09:29]** Toda vez que eu estou executando ali a criação de um recurso e estou botando o ambiente aqui com o Workspace, eu posso adicionar isso como tag, eu posso concatenar arquivo, eu posso mudar ali o nome dos meus elementos de infraestrutura. Cara, eu posso fazer aqui N coisas baseado no Terraform Workspace. Então, com o Terraform Workspace, você ganha a possibilidade de criar diversos ambientes utilizando um único projeto e utilizando o setup de variáveis dependendo do ambiente. Com isso, você tem um reaproveitamento fenomenal no seu projeto Terraform por vários ambientes. Você pode criar desenvolvimento, homologação, produção, como eu fiz aqui de exemplo, ou muitos outros.

**[10:15]** Você pode criar ambientes até para diversas equipes, nomear, criando um reaproveitamento maior do seu projeto Terraform.

---

← [Workspace delete](../m12-terraform-workspace/dp12-m12-a06-workspace-delete.md) · [Criando sua infra com Workspaces](../m13-momento-hands-on-04/dp12-m13-a01-criando-sua-infra-com-workspaces.md) →
