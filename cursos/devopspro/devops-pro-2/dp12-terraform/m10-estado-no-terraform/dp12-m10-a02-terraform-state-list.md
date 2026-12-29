---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Estado no Terraform"
aula: 2
titulo: "Terraform state list"
duracao: "03:58"
status: transcrita
conteudo_id: 278
video_id: "7bd9a719-0cc3-467b-bdc8-5f8e9315a1c9"
temas: []
---

# Terraform state list

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Estado no Terraform](dp12-m10-estado-no-terraform.md)

← [Introdução](../m10-estado-no-terraform/dp12-m10-a01-introducao.md) · [Terraform show e state show](../m10-estado-no-terraform/dp12-m10-a03-terraform-show-e-state-show.md) →

## Conteúdo

ARQUIVOS DA AULA

[https://drive.google.com/drive/folders/1z5tn2-tjxFILHi7BFsx0hrcFXaeKHgSJ?usp=drive_link](https://drive.google.com/drive/folders/1z5tn2-tjxFILHi7BFsx0hrcFXaeKHgSJ?usp=drive_link)

## Transcrição

**[00:00]** O primeiro deles é o Terraform List. Ele lista todos os recursos do projeto e filtra ali, caso você defina um filtro, para você ver o recurso ali pelo ID. Então, eu vou agora compartilhar aqui minha tela. Deixa eu voltar aqui. Beleza, compartilhada aqui a minha tela. Esse código que eu estou utilizando aqui, ele vai estar na plataforma aí embaixo eu vou colocar esse arquivo aí você vai poder utilizar depois beleza bom então eu vou fazer o seguinte eu vou abrir aqui o meu terminal primeiro eu vou criar essa infraestrutura terraform init, certo? E depois eu vou botar aqui, Terraform apply.

**[00:46]** Isso aqui você já fez, está cansado de fazer. Esse projeto aqui, ele é um projeto onde eu crio vários arquivos. Eu estou criando vários arquivos com o nome de pets. E ele criou aqui para mim o 0 arquivo txt, o 1, 2 e o 3. Aqui no caso, 4. de 0 a 4 arquivos. Eu tenho aqui o nome dos meus patches. Agora eu vou fazer o seguinte, eu tenho aqui o meu projeto criado, eu tenho o Terraform TF State criado, o meu arquivo aqui com todo o estado do meu projeto. Como eu falei, você não vai mexer nesse arquivo aqui diretamente. Você não vai fazer alteração diretamente nesse arquivo e nem vai deletar esse cara. Se você deleta esse cara, perdeu ali o estado, ele vai considerar que é um projeto do zero, que não foi feito nada, e você vai perder o estado atual.

**[01:41]** Então, agora vamos aprender primeiro o comando terraform state list. Então, para executar ele, mole, eu vou estar aqui no diretório do projeto, terraform state list. Aqui, ele vai me dar todos os recursos que foram criados até agora no meu projeto terraform. Ele vai pegar todos os recursos que estão aqui nesse arquivo e vai listar para mim. Então aqui eu vejo todos os recursos que estão criados e eu posso também utilizar o Terraform State List passando aqui o recurso que eu quero listar. Por exemplo, local file arquivo.

**[02:27]** Ele vai listar para mim todos os recursos criados pelo local file ponto arquivo, que é esse carinha aqui. Como são quatro recursos que eu criei, porque eu estou utilizando aqui o count e estou criando quatro recursos, ele vai me mostrar aqui todos eles. Vai me dar uma lista de recursos. Local file, arquivo. Local file, o arquivo zero. O arquivo um, o arquivo dois e o arquivo três. Igualzinho está aqui, né? E o que está aqui no meu arquivo de estado, certo? E eu também posso fazer o seguinte, eu posso executar o terraform state list, passando aqui o id. O id eu posso ver aqui no meu arquivo.

**[03:16]** Esse carinha aqui, cadê? Vamos lá, deixa eu pegar aqui. Esse carinha aqui é o id do meu recurso. Eu posso então pegar esse cara, botar aqui, esse carinha aqui é o ID do meu recurso. Eu posso, então, pegar esse cara, botar aqui, colar, e ele vai mostrar para mim exatamente qual é o recurso. Então, sempre que eu quero saber quais recursos que eu tenho criados no meu estado atual do Terraform, eu vou utilizar o Terraform State List, listando ali, vazio, ele vai listar todos. Passando ali o nome do meu recurso no projeto, ele vai me mostrar todos os recursos que foram criados. E eu posso passar o ID também, e ele vai me mostrar o recurso também. Certo? Esse é o Terraform List.

---

← [Introdução](../m10-estado-no-terraform/dp12-m10-a01-introducao.md) · [Terraform show e state show](../m10-estado-no-terraform/dp12-m10-a03-terraform-show-e-state-show.md) →
