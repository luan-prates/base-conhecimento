---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Meta Arguments"
aula: 4
titulo: "for each"
duracao: "02:32"
status: transcrita
conteudo_id: 258
video_id: "ff3b69fd-dc72-4f63-8c88-4dd40caf52e2"
temas: []
---

# for each

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Meta Arguments](dp12-m04-meta-arguments.md)

← [Count](../m04-meta-arguments/dp12-m04-a03-count.md) · [Objetivo do Hands On](../m05-momento-hands-on-02/dp12-m05-a01-objetivo-do-hands-on.md) →

## Transcrição

**[00:00]** Um outro que eu quero te mostrar agora é o for each. Esse carinha, ele vai fazer justamente a interação ali, ele vai varrer um set ou um map, ele não trabalha com lista, e vai utilizar para justamente criar aqui os resources. Diferente aqui do count, que utiliza um número e vai incrementando, o for each vai varrer esse sete ou esse MEP então aqui eu já vou mudar eu vou utilizar aqui aqui, criar uns 3 aqui, né?

**[00:48]** Vou botar o 2, aqui no caso um 3, e aqui no caso eu vou botar o var.contador. E aqui vai ser diferente também. Ao invés de pegar aqui o índice, eu vou pegar aqui o it.key certo? e vou utilizar esse carinha, ele vai pegar cada um desses valores e vai inserir aqui, caso eu mude ele vai mudar aqui também deixa eu pegar aqui, agora colocar esse carinha pra rodar vou botar aqui ele só funciona como ah, deixa eu, vou botar aqui, ele só funciona como, ah, vou botar aqui o type como set de string, especificar aqui o tipo e vou aplicar, olha lá, eu tenho que especificar senão ele acha que é uma lista, e aqui no caso ele destruiu porque tinha uma porrada de elementos e agora aqui ele concatenou o arquivo o valor e criou aqui para mim então você pode utilizar o depend-on para criar uma dependência caso não existe uma dependência implícita nos recursos, você pode utilizar um count para criar uma estrutura de repetição para criar os seus recursos e pode utilizar também o for it para criar uma estrutura também de repetição, só que utilizando valores de um set ou de um map.

**[02:18]** Agora vamos pegar aqui o nosso projeto, dar uma refatorada nele, dar uma melhorada, melhorar as variáveis, projeto, dar uma refatorada nele, dar uma melhorada, melhorar as variáveis, melhorar a estrutura, colocar ali algo mais evoluído utilizando os conceitos que você aprendeu agora.

---

← [Count](../m04-meta-arguments/dp12-m04-a03-count.md) · [Objetivo do Hands On](../m05-momento-hands-on-02/dp12-m05-a01-objetivo-do-hands-on.md) →
