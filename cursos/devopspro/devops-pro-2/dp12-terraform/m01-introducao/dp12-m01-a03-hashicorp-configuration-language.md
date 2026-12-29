---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Introdução"
aula: 3
titulo: "Hashicorp Configuration Language"
duracao: "02:42"
status: transcrita
conteudo_id: 238
video_id: "1a4041c8-c071-45d0-aaad-f28f77ddc61e"
temas: []
---

# Hashicorp Configuration Language

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Introdução](dp12-m01-introducao.md)

← [Terraform e seus concorrentes](../m01-introducao/dp12-m01-a02-terraform-e-seus-concorrentes.md) · [Tipos de Blocos](../m01-introducao/dp12-m01-a04-tipos-de-blocos.md) →

## Transcrição

**[00:00]** Você já sabe que o Terraform trabalha de forma declarativa, onde você declara os elementos de infraestrutura que você quer naquele projeto e quando você aplica esse projeto, o Terraform vai lá e cria esses elementos para você no Cloud Provider. E para fazer o uso, para declarar esses elementos, você vai utilizar o HashCorp Configuration Language, que é a linguagem utilizada no terraform que você vai declarar tudo isso no seu projeto a estrutura do hashcorp configuration language é a seguinte o hashcorp configuration language ou hcl para ficar mais fácil de falar ele trabalha baseado em blocos você vai criar e vários blocos no seu projeto e depois aplicar no Terraform.

**[00:46]** E a estrutura de bloco é a seguinte, você primeiro tem que colocar o tipo de bloco, que é o block type. Você vai ver vários ali em seguida, tem resource, tem data source, tem output, variable, você vai ver tudo isso mais para frente, mas depois que você declara o tipo de bloco você vai utilizar o bloco label o bloco label depende aí do tipo de bloco que você tá criando você vai ter um ou mais bloco label sempre vai ser utilizado um ali para você especificar o nome dele no projeto porque aí você vai referenciar ele em outros blocos, vai pegar algum dado de output. A gente vai ver mais isso na frente, mas a quantidade de block labels ali varia.

**[01:31]** Você pode ter um block label para especificar um subtipo daquele bloco. Enfim, você vai ter sempre um, mas pode ter mais de um. Em seguida, dentro desse bloco, você vai ter o identificador e também o expression, que é a expressão. Esses caras funcionam para você parametrizar os blocos, colocar ali um nome, por exemplo, colocar ali um range de IP, depende ali do que você vai utilizar como block type ou também como subtipo. Mas a estrutura do HashCorp Configuration Language, do HCL, é exatamente essa. Blocos onde você declara um tipo de bloco, o block label e o identificador e a expressão. O identificador e a expressão, eles lembram muito os parâmetros de uma função. Na verdade, isso tudo parece muito, muito. Se você é programador, você entende de programação, você vai ver que parece muito um bloco de função.

**[02:30]** E a ideia é mais ou menos essa mesmo. Então agora vamos entender melhor quais são os tipos de blocos, os principais tipos de blocos que você vai utilizar no Terraform.

---

← [Terraform e seus concorrentes](../m01-introducao/dp12-m01-a02-terraform-e-seus-concorrentes.md) · [Tipos de Blocos](../m01-introducao/dp12-m01-a04-tipos-de-blocos.md) →
