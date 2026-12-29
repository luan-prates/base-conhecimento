---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Momento Hands On 01"
aula: 5
titulo: "Organizando o Projeto"
duracao: "03:21"
status: transcrita
conteudo_id: 244
video_id: "1d574d3f-d07e-4ca5-81ac-3abeaf5e0411"
temas: []
---

# Organizando o Projeto

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Momento Hands On 01](dp12-m02-momento-hands-on-01.md)

← [Criando o Projeto com Terraform](../m02-momento-hands-on-01/dp12-m02-a04-criando-o-projeto-com-terraform.md) · [Introdução](../m03-variables/dp12-m03-a01-introducao.md) →

## Transcrição

**[00:00]** Legal, o projeto foi criado, tudo direitinho, funcionando numa boa. Mas, cara, vamos dar uma olhada aqui. Deixa eu mostrar aqui o projeto. Está uma zona. Tem aqui Provider, Terraform, tem aqui um monte de bloco, tudo junto. Variable, Output, tudo no mesmo lugar. Vamos dar uma organizada nisso aqui seguir boas práticas de um profissional diferenciado no mercado que sabe trabalhar com infraestrutura como código com terraforme e aqui eu tenho que fazer uma organização tem que dar uma refatorada aqui nesse código então a primeira coisa que eu vou fazer é separar aqui o que é cada recurso, né? Tudo separado por blocos.

**[00:46]** Eu vou criar aqui, primeiro, o providers. Colocar aqui providers.tf e aqui, opa, botei até dois S aqui. Providers aqui. E vou colocar o meu provider na da digitalojo, certo? Vou pegar aqui também e vou criar o bloco de variables, é o arquivo onde eu vou colocar os blocos de variables, eu pego aqui, eu pego aqui, pegar variables e colocar tudo aqui. Vou botar também aqui o outputs.tf E aí mesma coisa, vou criar aqui, vou botar ele aqui dentro. E agora, vamos dar uma olhada. Aqui agora eu só tenho os de source. Ah, posso colocar aqui também, né? Claro.

**[01:52]** datasource.tf E aí eu boto aqui o datasource. Beleza? E aqui eu coloco só os meus recursos. Ah, Fabrício, mas eu posso organizar aqui de uma outra forma, colocando os drops? Pode. Essa aqui é uma organização básica, mas o que eu quero dizer é o seguinte, é uma boa prática você pegar ali blocos que fazem sentido ali unidos, por exemplo, variables, faz sentido estar todas as variáveis juntas, o output mesma coisa. Organizar o código é uma boa prática e é muito comum fazer essa separação de providers, data sources, outputs, variables, isso aqui vai fazer com que você consiga visualizar melhor o projeto. Quero ver ali onde estão as minhas variáveis.

**[02:45]** Então, aqui. Quero ver meus outputs. Então, aqui. O meu projeto completo. Está aqui. Depois a gente vai ver como melhorar isso, reaproveitar melhor utilizando módulos. Mas, cara, aqui, dessa forma, você vê que já fica muito mais organizado e uma forma muito mais profissional do que simplesmente tudo junto. E se eu vir aqui e executar o Terraform Plan, no caso, ele vai mostrar tudo a mesma coisa, não muda nada. Só realmente fica muito mais organizado o projeto.

---

← [Criando o Projeto com Terraform](../m02-momento-hands-on-01/dp12-m02-a04-criando-o-projeto-com-terraform.md) · [Introdução](../m03-variables/dp12-m03-a01-introducao.md) →
