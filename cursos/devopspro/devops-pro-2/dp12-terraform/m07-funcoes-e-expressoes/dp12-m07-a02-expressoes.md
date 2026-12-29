---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Funções e Expressões"
aula: 2
titulo: "Expressões"
duracao: "06:43"
status: transcrita
conteudo_id: 267
video_id: "b9ffaf15-659e-482c-9080-73597a76fee2"
temas: []
---

# Expressões

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Funções e Expressões](dp12-m07-funcoes-e-expressoes.md)

← [Funções](../m07-funcoes-e-expressoes/dp12-m07-a01-funcoes.md) · [Terraform console](../m07-funcoes-e-expressoes/dp12-m07-a03-terraform-console.md) →

## Transcrição

**[00:00]** Bom, então agora vamos falar sobre as expressões. Lembra que eu falei sobre a estrutura de um bloco no Terraform, onde eu tenho o block type, o block label, e eu tenho os identificadores e as expressões? Então, expressões nada mais são do que valores que podem ser valores simples, como os que a gente já trabalhou aqui, onde eu coloco lá uma string, coloco um número, coloco uma lista, coloco um map, por aí vai. Ou valores complexos, onde eu posso fazer algumas manipulações em valores simples, resultando em um valor final. Por exemplo, eu tenho expressões aritméticas, como soma, né? Soma, subtração, divisão. Eu posso, por exemplo, aqui, ó, onde eu tenho o content file, vou tirar esse cara aqui e eu vou botar, sei lá, 50 mais 10.

**[00:58]** E agora, executo aqui, ele vai mostrar pra mim um valor 60 lá no meu texto. Posso utilizar também variáveis, onde eu defino aqui a minha variable, boto aqui um valor, e eu vou definir aqui um valor default, para não ter que colocar terraform, tfbars e tal, coloco aqui 40. colocar terraform tfvars e tal, coloco aqui 40. E aí eu boto aqui 50 mais 10 mais var.valor para fazer aqui uma expressão aritmética onde eu envolvo soma. Posso aqui, boto apply, yes, vamos voltar aqui em arquivo, 100, beleza, agora eu quero colocar aqui, 50 menos 10 mais 40 vamos ver o que ele vai me mostrar aqui ele já botou aqui para eliminar, 80 então eu posso fazer expressões aritméticas, soma, subtração divisão, vamos fazer aqui com divisão também, onde eu vou colocar aqui vou botar aqui direto o valor certo, e Vamos fazer aqui com divisão também. Onde eu vou colocar aqui.

**[02:06]** Vou botar aqui direto o valor. Certo? E agora aplico aqui. Vamos ver o que vai aparecer. Ele vai mostrar 1.25. Posso fazer aqui também multiplicação. Para quem já está acostumado com script, com programação. Vai se sentir mais ou menos em casa. Aqui foi para 2000, se eu ver aqui, está aqui 2000. Então eu tenho expressões aritméticas, eu tenho também expressões lógicas, como por exemplo, eu posso colocar aqui var.valor igual a 10. Será que esse cara aqui é igual a 10? Ele vai me retornar verdadeiro ou falso. No caso, retornou falso. E aqui, falso. E aqui, o valor. Posso colocar aqui 10, salvar, aplicar esse carinha e ele vai retornar ali, true, beleza, verdadeiro.

**[03:06]** Com isso, com essas expressões condicionais, eu posso também fazer estruturas de definição, estruturas de decisão, como por exemplo if else, posso colocar aqui, var.valor e colocar aqui, o valor é maior que 10? Se ele for maior que 10, ele coloca aqui maior. E se não for, ele coloca aqui menor. Então aqui eu consigo colocar estrutura de decisão. Dou um apply, yes, beleza, bota menor. Certo? Eu não coloquei aqui no caso igual, mas beleza, não tem problema.

**[03:52]** Se eu colocar aqui, deixa eu botar aqui 9. Aplico, apply, vem aqui, ó, menor. Então eu consigo também colocar estruturas de decisão. Então eu consigo também colocar estruturas de decisão. E eu também consigo colocar estruturas de repetição ou expressões em laço. Então aqui eu posso colocar, por exemplo, vou botar aqui um join para ele juntar aqui todos os elementos e fazer aqui uma estrutura que é o seguinte. eu vou botar aqui para ele juntar aqui uma lista, só que essa lista vai ser o seguinte, eu vou pegar aqui essa variável valor, que eu vou mudar aqui, vou botar uma lista, deixa só eu depois coloco aqui alguns valores, mas eu vou pegar essa lista aqui e vou estruturar uma estrutura.

**[04:49]** Estruturar uma estrutura. Mas eu vou montar uma estrutura de repetição. Aqui ele vai em todos os itens dentro do valor aqui. Do var valor. Opa, cadê aqui? var.valor. E aqui o que ele vai fazer para cada item que ele varrer nessa lista? Ele vai subir aqui, vai dar um upper na string. Então, revisando aqui, deixa eu botar aqui também, ó, Docker, Jenkins e Terraform. Terraform.

**[05:36]** Então, aqui, ó, novamente, eu vou pegar essa lista aqui com os valores, eu vou varrer aqui, botando cada um no v, na variável v e cada um desses caras eu vou ter ação de dar um upper e no final eu vou fazer aqui um join então vamos lá executo aqui beleza, olha lá, arquivo.txt, docker, jenkins e o terraform tudo com o up, fazendo aqui a interação poderia utilizar aqui também o trim space, né, e colocar aqui, ó, vários espaços e aí eu resolvo aquele problema que eu tive antes, com o join aqui onde eu queria tirar os espaços e ele só tirou aqui do primeiro e do último.

**[06:30]** Dessa forma aqui, eu aplico, veja lá, yes, ok, veja aqui, agora resolveu, tirou aqui todo o espaço.

---

← [Funções](../m07-funcoes-e-expressoes/dp12-m07-a01-funcoes.md) · [Terraform console](../m07-funcoes-e-expressoes/dp12-m07-a03-terraform-console.md) →
