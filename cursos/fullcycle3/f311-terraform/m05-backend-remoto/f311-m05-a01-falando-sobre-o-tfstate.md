---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Backend remoto"
aula: 1
titulo: "Falando sobre o tfstate"
duracao: "03:33"
status: transcrita
conteudo_id: 7324
video_id: "dcfd53df-4fdc-491d-9768-69ce2bb0d91d"
temas: []
---

# Falando sobre o tfstate

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Backend remoto](f311-m05-backend-remoto.md)

← [Vendo resultado final](../m04-modulos/f311-m04-a06-vendo-resultado-final.md) · [Jogando tfstate no S3](../m05-backend-remoto/f311-m05-a02-jogando-tfstate-no-s3.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente botou os nossos módulos pra subir, a gente viu que tudo funcionou bonitinho, mas agora a gente tem um outro desafio e isso aí realmente é algo que é muito, mas muito importante mesmo você se ligar. Que é o seguinte, inclusive no final do vídeo eu acabei falando isso pra vocês do vídeo anterior. Seguinte galera, quando, deixa eu fechar todos os arquivos, vai ficar mais fácil aqui a gente entender toda a coisa. Quando a gente trabalha com o Terraform, você vai ver que a gente tem o nosso main, a gente tem o nosso providers aqui, eu poderia deixar tudo no mesmo arquivo inclusive, deixar tudo no mesmo arquivo, já que ele está tão pequenininho.

**[00:47]** Tem gente que trabalha esse arquivo como versions e etc. Eu vou deixar tudo no mesmo arquivo, assim fica mais simples aqui pra gente. Agora, o que é o grande ponto de tudo isso? Seguinte, tudo isso que a gente fez e quando isso é executado, no final das contas ele vai gerar esse arquivo aqui, o terraform tfstate. Esse cara aqui no final das contas, ele tem todos os detalhes de tudo que tem lá no nosso cluster. Ele tem os detalhes do security group da VPC, ele tem os detalhes do nosso cluster, do node group, ele tem tudo que a gente precisa saber em relação a todas as configurações de tudo que está provisionado. Então é por conta disso que o Terraform facilita muito a vida, porque ele sabe tudo do que a gente precisa. O grande ponto é que se eu for manualmente agora, lá no meu AWS e fizer algumas alterações, isso vai dar conflito com o meu Terraform e pode gerar um comportamento bem inesperado.

**[01:57]** E é por conta disso que é super recomendado que você nunca mexa em nada lá no AWS se você estiver trabalhando com o Terraform. O que você vai fazer no final das contas? Você vai mexer sempre no Terraform pra fazer as alterações lá. E essas alterações vão ser sempre refletidas aqui no meu terraform.tfstate. Agora o grande ponto é, e se eu perder esse arquivo? E se eu fizer alguma alteração nesse tfstate porque eu mudei? E um outro amigo meu que está mexendo com o mesmo Terraform, ele fizer uma alteração e os tfstates não vão bater e aí vai dar ruim. Por quê? Porque se eu fiz uma alteração e o outro cara fez outra alteração, os meus tfstates são diferentes, então realmente vai dar ruim.

**[02:49]** Então já pensou se a gente pudesse centralizar esse cara aqui? Se esse tfstate ele não ficasse nem na minha máquina, nem na máquina do meu colega de trabalho. Se esse tfstate ele ficasse remoto. Então é isso que a gente vai ver nesse capítulo aqui, como que a gente consegue garantir que esse camarada não vai ser perdido na minha máquina e que esse camarada não vai ter conflito com as alterações que um outro colega de trabalho acabou fazendo. Então no próximo vídeo a gente vai fazer exatamente isso, a gente vai conseguir jogar esse camarada em algum lugar e eu já vou te mostrar como funciona isso. Então vamos lá!

---

← [Vendo resultado final](../m04-modulos/f311-m04-a06-vendo-resultado-final.md) · [Jogando tfstate no S3](../m05-backend-remoto/f311-m05-a02-jogando-tfstate-no-s3.md) →
