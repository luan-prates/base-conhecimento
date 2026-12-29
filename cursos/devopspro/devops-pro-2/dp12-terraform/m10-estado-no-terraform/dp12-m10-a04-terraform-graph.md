---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Estado no Terraform"
aula: 4
titulo: "Terraform graph"
duracao: "02:41"
status: transcrita
conteudo_id: 280
video_id: "675b5929-8d63-44a1-9b1d-cc8d9c40ab16"
temas: []
---

# Terraform graph

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Estado no Terraform](dp12-m10-estado-no-terraform.md)

← [Terraform show e state show](../m10-estado-no-terraform/dp12-m10-a03-terraform-show-e-state-show.md) · [Terraform taint e Untaint](../m10-estado-no-terraform/dp12-m10-a05-terraform-taint-e-untaint.md) →

## Conteúdo

Link de instalação do GraphViz

[http://www.graphviz.org/download/](http://www.graphviz.org/download/)

## Transcrição

**[00:00]** Vamos agora para um outro recurso do Terraform, que é o Terraform Graph. Se eu vir aqui, deixa eu limpar aqui. Terraform Graph. Você vai conseguir visualizar graficamente o estado do seu projeto Terraform. Mas como você vê aqui, ele cria uma saída que nada mais é do que um arquivo. Então você precisa utilizar o GraphVis, porque esse cara gera uma saída dot. Então você precisa do GraphVis, que é uma ferramenta que tem disponível para Linux, que você consegue visualizar esse arquivo graficamente. Esse cara está aqui, é esse projeto aqui aqui tem todo o passo a passo de instalação como é que você instala esse pacote tanto Windows Linux Mac você vai poder utilizar em todas as plataformas e você vai conseguir visualizar graficamente eu vou mostrar aqui agora para você instalar eu vou colocar ali o link em baixo para você conseguir fazer a instalação e fazer exatamente o que eu vou fazer aqui então vem aqui ó vou dar um clear e vou executar o comando terraform graph certo e aí eu vou passar aqui, ó, dot menos t svg e vou criar uma imagem.

**[01:29]** Imagem ponto svg. Executo. Não está instalado aqui, ó. Olha que legal. Então a gente vai fazer a instalação agora, né, para você ver aqui como fazer. No caso, eu estou utilizando o Ubuntu ok e faço aqui a instalação beleza ok instalado vou executar aqui de novo o comando tá lá gerou a saída, eu vou abrir lá no explorer, aqui o meu arquivo, a imagem, abriu aqui na outra janela, deixa eu pegar aqui, eu tenho aqui exatamente tudo graficamente como está aqui os recursos, root, local, local file, tem aqui todos os meus elementos e eu vejo graficamente.

**[02:32]** Bem maneiro esse carinha, isso aqui ajuda bastante na hora de você visualizar aqui o seu projeto, ver todos os recursos.

---

← [Terraform show e state show](../m10-estado-no-terraform/dp12-m10-a03-terraform-show-e-state-show.md) · [Terraform taint e Untaint](../m10-estado-no-terraform/dp12-m10-a05-terraform-taint-e-untaint.md) →
