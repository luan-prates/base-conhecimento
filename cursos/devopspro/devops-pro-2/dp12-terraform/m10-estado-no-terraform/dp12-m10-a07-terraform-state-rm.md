---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Estado no Terraform"
aula: 7
titulo: "Terraform state rm"
duracao: "04:50"
status: transcrita
conteudo_id: 283
video_id: "9ddfd5df-a1f0-41b6-9e36-9d98abda34c2"
temas: []
---

# Terraform state rm

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Estado no Terraform](dp12-m10-estado-no-terraform.md)

← [Terraform move](../m10-estado-no-terraform/dp12-m10-a06-terraform-move.md) · [Terraform import](../m10-estado-no-terraform/dp12-m10-a08-terraform-import.md) →

## Conteúdo

ARQUIVOS DA AULA
[https://drive.google.com/drive/folders/1R55PIjZ0BQOjQJ0Ly1wAi1XmlMc64YvL?usp=drive_link](https://drive.google.com/drive/folders/1R55PIjZ0BQOjQJ0Ly1wAi1XmlMc64YvL?usp=drive_link)

## Transcrição

**[00:00]** Bom, agora que você conseguiu mover os recursos do seu projeto Terraform, mover o estado dos seus recursos, eu quero mostrar um outro ferramental do Terraform, que é o Terraform StateRM, que é o State Remove. O que vai fazer o State Remove? Ele vai remover um recurso do seu projeto Terraform. O recurso vai deixar de ser gerenciado pelo seu projeto Terraform. Então, se você quer remover um recurso que você não vai mais utilizar, mas ele é utilizado em outros projetos, você vai utilizar esse caso. Você vai utilizar o Terraform StateRM. Então, deixa eu rodar aqui para mostrar como ele funciona.

**[00:45]** Aqui, no caso, tudo certo. Já tenho aqui o meu recurso criado. Tenho o meu state criado também. Lembrando que o código vai estar aí na plataforma. Então, fica de boa. É só você pegar o código e fazer aqui junto comigo. E eu vou agora fazer uma alteração aqui. Eu vou criar aqui novamente o variable, vou botar aqui o count, botar aqui o default, 4, botar aqui o count novamente pegando var count mesma coisa pegando aqui o count.index botando aqui o count-index botando aqui o meu arquivo e botando aqui o count. O que vai acontecer aqui se eu executar o projeto? Deixa eu voltar aqui terraform plan, vamos ver o plano aqui colocou aqui a quantidade, count, ah deixa eu colocar aqui quantidade Melhor.

**[02:23]** Beleza. Ah, vou ter que traço. Ok. Plano, ok. Vou botar um fmt aqui só para formatar. E vamos executar aqui novamente o plano. O que vai acontecer aqui? Ele vai remover aqui o arquivo que eu tenho inicialmente, porque eu estou mudando ele e vai remover esse cara. Só que eu não quero. Eu mudei aqui o projeto, ele vai recriar o recurso, mas eu quero manter esse recurso porque, cara, eu estou utilizando em outro lugar, estou utilizando em outro projeto, eu quero pegar esse recurso e manter sem que o meu projeto Terraform gerencie ele mais.

**[03:13]** Eu quero remover ele aqui.arquivo certo vou remover esse cara rm para o random random patch ponto patch removeu, agora se eu executar o plan novamente olha lá, ele vai criar tudo do zero mas vai manter lá o meu arquivo que é exatamente o que eu quero eu quero remover aí os recursos e trabalhar agora tranquilo e calmo sem comprometer o que eu tinha vou executar o apply executa o apply e ele vai criar se eu for lá no meu diretório aqui ó eu tenho os arquivos os novos mas o meu arquivo antigo está aqui ainda.

**[04:27]** Por quê? Porque eu removi ele do projeto, ele não está sendo mais gerenciado pelo Terraform e vai ficar aqui de boa. Beleza? Então, se você tem um recurso, não quer utilizar mais no projeto, mas quer manter ele,form state rm vai tirar do seu gerenciamento do projeto e você vai utilizar depois tranquilo e calmo

---

← [Terraform move](../m10-estado-no-terraform/dp12-m10-a06-terraform-move.md) · [Terraform import](../m10-estado-no-terraform/dp12-m10-a08-terraform-import.md) →
