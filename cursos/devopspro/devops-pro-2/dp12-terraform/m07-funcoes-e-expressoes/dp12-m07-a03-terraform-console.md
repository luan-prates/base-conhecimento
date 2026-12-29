---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Funções e Expressões"
aula: 3
titulo: "Terraform console"
duracao: "06:30"
status: transcrita
conteudo_id: 268
video_id: "a1e00325-8ca4-4cd3-b0f2-47d39098ed86"
temas: []
---

# Terraform console

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Funções e Expressões](dp12-m07-funcoes-e-expressoes.md)

← [Expressões](../m07-funcoes-e-expressoes/dp12-m07-a02-expressoes.md) · [Projeto utilizando funções](../m08-momento-hands-on-03/dp12-m08-a01-projeto-utilizando-funcoes.md) →

## Transcrição

**[00:00]** Bom, mas agora também tem um problema que eu tive aqui. Não é bem um problema, mas algo que atrapalha no dia a dia. Para eu verificar o resultado de uma função ou verificar o resultado de uma expressão, eu tive que criar aqui um projeto com local file, colocar o resultado em um arquivo para depois ver o que acontecia. Isso não é muito prático no dia a dia, mas para resolver isso o Terraform ele tem o Terraform Console, onde eu consigo debugar os valores e o resultado de funções ou de expressões. Então com um projeto aqui, por exemplo, eu posso abrir aqui no terminal e fazer o seguinte eu posso abrir aqui terraform console tá e aí eu coloco var.valor aí olha lá ele me mostra tem uma lista com essas strings aqui docker Jenkins terraform posso pegar aqui ó por exemplo esse join aqui que eu coloquei aqui no arquivo, executar aqui e ele já me mostra o resultado, posso montar uma estrutura aqui também de decisão, var ponto valor aqui no caso pegando o índice 0 e colocando aqui se ele é igual a, deixa eu ver aqui, doc.

**[01:31]** No caso, se for igual a doc, ele vai mostrar aqui o var.valor zero. Opa, zero. E se não for, ele vai mostrar aqui, seipa, zero. E se não for, ele vai me mostrar aqui, sei lá, nada. Executo, ele me mostra nada. Por quê? Porque o docker não é igual a docker, porque tem esses espaços aqui. Mas aí eu posso fazer aqui uma combinação. Eu posso pegar aqui o trinspace aqui uma combinação. Eu posso pegar aqui o trinspace aqui pegar aqui esse trinspace, colocar aqui, ele vai me retornar uma lista e aí eu executo.

**[02:16]** Olha lá, ele me mostra o valor, que no caso é o docker. Por que ele está me mostrando aqui com esses espaços? Porque eu estou pegando o valor original, não estou pegando o valor manipulado. Então, olha como eu consigo debugar, consigo verificar um retorno, verificar se eu estou utilizando a expressão correta, utilizando aqui o Terraform Console. No dia a dia, isso aqui vai te ajudar bastante quando você for trabalhar ali manipulando valores, utilizando as expressões e também as funções. Por exemplo, posso colocar aqui, file. E aí eu vou colocar justamente o meu ssh barra terraform.pub. Opa, fiz besteira aqui, né?

**[03:04]** Cadê aqui, ah, tem que botar string né, faz certo que dá certo, bota aqui, olha lá, mostrou corretamente, faz certo que dá certo brother, não, você vê, fazendo essas cagadas, esquece aspas né, mas, cara, o Terraform Console vai te ajudar justamente com isso. Se eu tivesse que ficar executando isso e, putz, esqueci uma aspas, cara, ajuda pra caramba. Agora que você sabe como utilizar expressões e funções, tem um recurso muito irado que eu posso colocar aqui. Quem nunca imputou um dado errado em um projeto? A gente tinha que colocar valor positivo, colocou negativo, ou então colocou uma string num padrão errado.

**[03:52]** Isso é muito comum. E no Terraform é a mesma coisa. Pode ser que você coloque um dado ali que não deveria ser aquele dado. E para validar esse dado, para evitar que você execute o projeto com dados inválidos, eu posso adicionar nas variables a função de validação, validation. E aí você pode utilizar expressões e funções para definir a resposta, se é válida ou não, e dar um erro caso não seja válido. Então vamos fazer isso aqui. Eu vou fazer o seguinte, eu vou criar uma regra, um end, nessa lista aqui tem que ter a palavra Kubernetes. Pode ter Jenkins, pode ter Terraform, pode ter o que for, mas tem que ter ali o Kubernetes. Então vou adicionar aqui e vou definir a validation. Na validation eu adiciono a condition e a condition ela tem que retornar um booleano. Então aqui eu vou utilizar a função contains para verificar se dentro de uma lista, no caso aqui vai ser var valor mesmo, vai ser aqui a própria variável, e eu vou verificar se tem Kubernetes.

**[05:14]** E aí eu adiciono também o error message. Tem que ter Kubernetes nessa lista. E aí eu verifico aqui se tem ou se não tem. Executo aqui, cadê? Vem aqui, apply, do um yes. No caso tem, ele vai aqui me retornar, beleza. Se eu coloco aqui, vou tirar o Kubernetes, o que vai acontecer? Executo aqui um apply. Ele fala que tem um valor inválido aqui. Valor inválido. Então, vamos botar um exemplo aqui. Quando você está criando VMs, você está criando uma quantidade de máquinas virtuais.

**[06:04]** E você cria uma variável VM count, como já fizemos aqui. Não faz sentido receber valor negativo. Então, é uma trata ativa que você pode colocar. Enfim, tem várias validações que você pode utilizar no seu projeto, dependendo ali do que você está construindo. E, cara, utilizar isso aqui é uma excelente prática. Então, a partir de agora, começa a utilizar, beleza?

---

← [Expressões](../m07-funcoes-e-expressoes/dp12-m07-a02-expressoes.md) · [Projeto utilizando funções](../m08-momento-hands-on-03/dp12-m08-a01-projeto-utilizando-funcoes.md) →
