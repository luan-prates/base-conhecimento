---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Laboratório HandsOn 01 - Terraform"
aula: 2
titulo: "Setup iam"
duracao: "04:03"
status: transcrita
conteudo_id: 409
video_id: "0422da3b-8b5e-4bfa-a4f9-205ac665c0b8"
temas: []
---

# Setup iam

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Laboratório HandsOn 01 - Terraform](dp14-m08-laboratorio-handson-01-terraform.md)

← [Introdução](../m08-laboratorio-handson-01-terraform/dp14-m08-a01-introducao.md) · [VPC](../m08-laboratorio-handson-01-terraform/dp14-m08-a03-vpc.md) →

## Transcrição

**[00:00]** Beleza, então o primeiro passo aqui para a gente começar a utilizar o Terraform é criar as credenciais, as chaves de credenciais na AWS para poder utilizar o Terraform. Então aqui eu vou utilizar o mesmo cenário que a gente utilizou antes. Eu tenho aqui o usuário Tony Stark, o grupo de usuários Engenheiros Cloud. O Tony Stark não tem permissão ali para criar essa credencial então a gente vai ter que colocar ali para ele também ou a gente pode até criar um outro usuário chamado sei lá terraform aqui com as mesmas permissões do engenheiro cloud talvez vamos fazer isso vamos criar um novo usuário e criar essas credenciais aqui pra ele. Que aí a gente tem rastreabilidade do que tá sendo feito. Vai ser utilizado o que? O usuário Terraform. Então vamos fazer isso aqui.

**[00:51]** Eu entrei aqui no meu terminal, no meu terminal web, tô aqui como administrador, Norte da Virgínia. Vamos criar aqui o usuário, né, utilizando o IAM. Vamos criar aqui o usuário utilizando o IAM vamos criar aqui o usuário aula terraform para facilitar aqui a nossa vida então aqui ó tem diversos usuários eu já utilizei essa conta aqui é para algumas outras aulas eu tenho aulas eu tenho estudo o aula o administrador o Tony Stark aula, vou botar aqui labs underscore terraform, vai ser aqui o nosso usuário terraform. Aqui eu posso colocar acesso ao console, gerenciamento, interface web aqui da AWS, mas no caso aqui, como esse usuário vai ser pro terraform, não vai ter acesso. Assim, eu garanto que ninguém vai utilizar esse usuário aqui no gerenciamento da AWS por terminal web, certo?

**[01:51]** Então, vou dar aqui um próximo, certo? Vou colocar aqui como grupo de usuário, engenheiros cloud. Poderia criar um outro grupo com permissionamento diferente, mas aqui eu vou aproveitar. E aí, eu vou dar aqui um próximo e vou criar esse usuário beleza ele criou aqui o usuário para mim né o leves terraforme e agora eu vou vir nesse usuário e vou criar as credenciais de segurança que vão ser as credenciais que eu vou especificar no AWS série ou no projetoform, eu vou te mostrar das duas formas onde a gente consegue fazer o uso desse carinha. Vamos criar aqui, então, vai ser o command line interface Série I, e aqui eu vou botar aqui o compreendo, recomendação, parará, vou dar um avançar aqui, e eu vou botar aqui como Série I para oI para o terraform certo eu vou criar aqui a chave de acesso beleza ele vai criar aqui o par de chaves a chave de acesso e a chave de acesso secreta eu vou baixar aqui o arquivo CSV porque eu vou utilizar esse cara aqui depois. Então ele vai ter aqui, ó.

**[03:08]** Pegar aqui a chave de acesso. Ele baixou aqui pra mim, certo? Esse carinha aqui. Então eu tenho o access key e o secret access key. Esse aqui é o access key, né? Separado por vírgula. Aqui eu tenho o secret. E a gente vai utilizar ele aqui. Eu já vou fazer o seguinte. Eu vou pegar aqui as chaves de acesso e já vou executar aqui no meu terminal o AWS Configure, para especificar aqui no meu AWS CLI, beleza? Eu já vou pegar aqui, vou colocar aqui também, certo? Dessa forma, botar o default ist1 mesmo beleza então agora o meu aws-ri da minha máquina tá autenticado aqui com esse usuário terraform certo então criei a credencial de acesso criei aí a autenticação no aws-ri agora a gente pode ir direto para o projeto terraform

---

← [Introdução](../m08-laboratorio-handson-01-terraform/dp14-m08-a01-introducao.md) · [VPC](../m08-laboratorio-handson-01-terraform/dp14-m08-a03-vpc.md) →
