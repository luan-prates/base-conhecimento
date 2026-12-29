---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Terraform Modules"
aula: 2
titulo: "Criando um módulo"
duracao: "04:13"
status: transcrita
conteudo_id: 271
video_id: "c26fdf6d-b069-40f3-bc72-bcbddcca338e"
temas: []
---

# Criando um módulo

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Terraform Modules](dp12-m09-terraform-modules.md)

← [Introdução](../m09-terraform-modules/dp12-m09-a01-introducao.md) · [Módulo com variables e outputs](../m09-terraform-modules/dp12-m09-a03-modulo-com-variables-e-outputs.md) →

## Conteúdo

ARQUIVOS DA AULA

[https://drive.google.com/drive/folders/18FfzpsqLGtYY5PJtLT-aTLUdwqqLgDfD?usp=drive_link](https://drive.google.com/drive/folders/18FfzpsqLGtYY5PJtLT-aTLUdwqqLgDfD?usp=drive_link)

## Transcrição

**[00:00]** Então, para te mostrar como criar um módulo, eu vou abrir aqui o terminal, vou abrir o VSCode e vamos começar aqui a criar um módulo. Eu vou fazer o seguinte, eu tenho aqui um projeto inicial, simples, porque a ideia aqui é primeiro te mostrar a estrutura de um módulo, depois a gente vai fazer isso na prática, utilizando a DigitalOcean. Mas aqui eu tenho quatro recursos, tem quatro resources. Eu tenho dois que vão gerar nomes aleatórios de pets, mascotes para mim, o pet 1 e o 2, e eu tenho aqui dois local files. Então, na verdade, ele vai criar aqui dois pets, dois nomes de pets para mim, e eu vou dos nomes de patches para mim, armazenar em dois arquivos. e eu vou armazenar em dois arquivos.

**[00:48]** Esse arquivo aqui está na plataforma aí embaixo, é só você baixar e fazer a mesma coisa que eu fiz aqui. Cria um main.tf e coloca aí o conteúdo. Para inicializar, terraform init, você já sabe fazer isso, ele vai baixar o provider, no caso, o R hashCorp local, e a gente vai criar o projeto, vai aplicar o projeto e ver o que vai rolar. Bom, baixou aqui os plugins, o local e o random, e agora eu vou executar o Terraform Apply. Beleza? Yes. E agora vamos ver o resultado aqui arquivo beleza outro arquivo tá aqui ó os dois eles gerou aqui esses nomes aqui de mascote e tal e eu consegui executar mas agora eu quero fazer o seguinte eu quero deixar esse cara reaproveitado para encapsular a criação desses dois arquivos. Então aí eu vou criar o módulo.

**[01:46]** Para criar o meu módulo, eu vou primeiro destruir aqui, terraform destroy, certo? Beleza. E agora eu vou criar aqui um diretório. Opa, beleza. Modules. E eu vou botar aqui o meu diretório Pets. E aqui eu vou criar esse meu módulo. Eu vou pegar aqui o conteúdo e vou colocar dentro de Pets, porque eu já tenho aqui toda a estrutura criada. Eu tenho aqui os dois arquivos e também os dois Pets. Tão simples quanto isso. Vou pegar aqui o main e vou criar um outro main, porque esse meu projeto inicial, que era o módulo raiz, agora virou um módulo filho. E agora eu preciso criar novamente o módulo raiz para poder chamar esse módulo e criar aqui os dois arquivos. Então vem aqui, vou criar o main.tf e agora eu vou fechar aqui esse meu alerta e eu vou criar aqui o módulo, o bloco módulo e vou chamar ele de patch. Vou colocar aqui também o meu, deixa eu botar aqui minha label, vou colocar aqui qual é o source, que eu preciso definir onde está esse módulo que eu vou utilizar.

**[03:15]** Ele está aqui no caso, no diretório atual, módulos patch. Patch, vocês já até mostram aqui para mim. E agora eu já posso aplicar. Cara, olha a simplicidade que é você consumir um módulo e olha como é que fica simples você reaproveitar ali alguns elementos de recurso ou de infraestrutura. Eu peguei toda aquela complexidade de criar os dois arquivos, criei um módulo e fica muito mais simples utilizar e reutilizar nos meus projetos. Vem aqui, terraform, apply. Opa! Ah, tem que executar o init novamente. Terraform, init. Aí ele vai verificar que eu estou utilizando o módulo e tal. E agora eu dou um apply novamente.

**[04:03]** Olha lá. Criou aqui para mim os arquivos como era antes. Mesmo resultado, só que agora de uma forma muito mais simples e reaproveitável.

---

← [Introdução](../m09-terraform-modules/dp12-m09-a01-introducao.md) · [Módulo com variables e outputs](../m09-terraform-modules/dp12-m09-a03-modulo-com-variables-e-outputs.md) →
