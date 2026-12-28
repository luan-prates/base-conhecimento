---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Pensando como um Programador (usando Python e IA)"
modulo: "Aprendendo os elementos da programação através do Python"
aula: 9
titulo: "Dicionários (JSON)"
duracao: "05:36"
status: transcrita
conteudo_id: 79592
video_id: "849f0489-1467-4ab3-b359-f2defc9c1e13"
temas: []
---

# Dicionários (JSON)

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Pensando como um Programador (usando Python e IA)](../as13-pensando-como-um-programador-usando-python-e.md) › [Aprendendo os elementos da programação através do Python](as13-m02-aprendendo-os-elementos-da-programacao.md)

← [Quiz Listas – Pensando como um Programador (usando Python e IA)](../m02-aprendendo-os-elementos-da-programacao/as13-m02-a08-quiz-listas-pensando-como-um-programador-usando.md) · [Quiz Dicionários (JSON) – Pensando como um Programador (usando Python e IA)](../m02-aprendendo-os-elementos-da-programacao/as13-m02-a10-quiz-dicionarios-json-pensando-como-um.md) →

Material: <https://drive.google.com/file/d/1OWf6cSyUGOh3zxaLJvM6H5TxMos4UTn7/view?usp=sharing>

## Transcrição

**[00:00]** O próximo elemento aqui, muito importante de se entender, e talvez você já tenha ouvido falar desse nome, são os dicionários, ou conhecidos como JSON. Se digitar em JSON na internet, vão perceber que eles são, na verdade, estruturas de dados muito utilizados para a comunicação entre sistemas na web. Em geral, as informações são enviadas de um lugar para o outro, de um sistema para o outro. Pô, o meu tablet aqui vai conversar com o meu computador, eu vou fazer o meu computador conversar com o meu banco. Muitas das vezes, essa comunicação, os dados fluem em estruturas JSON. E no Python, elas levam o nome de dicionários. O que é um JSON? A gente pode interpretar ele como se fosse uma espécie de lista, ou seja, ele também guarda múltiplos valores de uma só vez, mas ele tem uma diferença. Esses valores, eles são guardados em pares.

**[00:45]** Isso aqui é um JSON, e eu quero que vocês pensem no seguinte problema. Imaginem que vocês estão construindo um aplicativo de um restaurante e vocês querem guardar, não só todas as listas de itens que o restaurante tem a vender, como também qual que é o preço de cada um desses caras. Se isso aqui fosse feito numa lista, seria um pouco complicado, porque a gente precisaria ter uma lista para os itens e depois uma lista para os preços. Mas como é que eu sei qual item tem qual preço? Talvez eu deveria guardar essa relação entre item e preço numa terceira lista, que indique qual elemento daqui se comunica com qual elemento de lá. Para poder alterar o valor do preço, eu teria que conseguir acertar certo qual que é a relação dele com o item. Cara, muito confuso. É muito mais fácil fazer isso com uma estrutura de pares, onde eu possa criar um elemento, isso aqui é um elemento, e no dicionário a gente faz isso através de uma chave.

**[01:35]** Eu coloco um elemento, no caso eu coloquei uma string, dois pontos e eu coloquei o seu valor. Ou seja, esse par de valores aqui, entre essas duas variáveis, ele digita um dicionário. E a gente pode criar múltiplos pares, posso fazer vários. Então no caso eu tenho a informação de hambúrguer 28,90, pizza 49,90, salada 22,50 e assim por diante. Todos eles separados por vírgula. Isso aqui é um dicionário e para determinados tipos de problemas é uma estrutura muito mais fácil de se trabalhar. Um ponto importante sobre dicionários. O elemento que vai na esquerda leva o nome de chave e o elemento da direita leva o nome de valor. Então a gente tem múltiplas chaves com múltiplos valores.

**[02:20]** É essa combinação entre chave e valor, o índice e o valor que está sendo guardado. Outra coisa importante, a gente poderia colocar qualquer coisa aqui. Por exemplo, não precisa ser um número, eu poderia colocar uma string, eu poderia guardar que esse valor aqui, na verdade, é uma lista de dois valores. Por exemplo, isso aqui funciona também. Ou seja, qualquer tipo de dado pode ser guardado aqui, porém aqui na minha chave eu posso usar apenas strings e números. Eu não posso tentar colocar uma lista aqui porque isso aqui não funciona. Um outro ponto importante é que eu também posso definir um dicionário em uma linha só. Eu não preciso ter esses entres aqui. Isso aqui de baixo seria o equivalente do de cima. Vamos começar com as quatro operações básicas agora. Como é que eu faço para encontrar um valor no dicionário, adicionar, remover e excluir?

**[03:06]** Para encontrar, da mesma forma como a gente fazia nas listas, utilizando a notação de colchete, aqui a gente faz passando a chave que a gente quer encontrar. Então, se lá a gente fazia com 0, 1, 2 e 3, aqui a gente passa com o identificador daquele valor. Ou seja, eu poderia criar uma variável chamada preçoPizza, que ela é igual ao meu cardápio procurando pela palavra pizza. Ao rodar isso aqui, eu tenho que ter 49,90. Se eu, de repente, trocar o valor para 49,80, o valor é atualizado corretamente. Para adicionar um valor no dicionário, o processo também é bem fácil. A gente vai lá e define o nosso dicionário. E eu posso vir aqui, marcar para ele um elemento que não existe ainda. Ou seja, eu acesso o elemento café. Reparem que a gente não tem elemento café aqui. E eu ponho o nosso elemento de atribuição, dizendo que agora eu quero que o elemento café seja 6,50.

**[03:56]** E se eu print o nosso dicionário, agora o café está aqui no final. Eu posso editar valores seguindo a mesma lógica. Basta que eu selecione aquele valor que eu quero editar, coloque o novo valor e ele faz a edição da mesma forma. E a remoção é um pouquinho diferente, porque existe uma palavrinha reservada no Python chamada del, que deleta variáveis para a gente. Então, para deletar um elemento, a gente utilizaria o del e apontaria qual é o valor que a gente quer deletar. No caso, eu passo o meu cardápio na chave brownie. Ao rodar isso aqui, reparem que depois a gente não tem mais o brownie marcado aqui dentro. Agora aqui eu tenho um pequeno exemplo mostrando uma pequena operação feita, por exemplo, de um usuário que pediu um hambúrguer, um suco e um brownie. Como é que a gente faz essa conta com os dicionários? Bem simples, aqui eu teria o nosso dicionário, eu poderia acessar apenas os valores, ou seja, utilizando a nossa primeira operação lá em cima, a de encontrar.

**[04:48]** Isso aqui para o Python seria representado, o Python substituiria isso aqui pelo valor encontrado aqui, 28,90, transformaria isso aqui em 28,90 e faria o mesmo para o suco, na qual o valor é 8, o mesmo para o brownie, na qual o valor é 14, somaria os três valores, guardaria na variável total e nos mostraria o final. Eu poderia, de repente, colocar que um usuário pediu dois hambúrgueres, basta multiplicar por aqui e ele rodaria. Para o Python, escrever isso aqui ou escrever o valor que está aqui, 28,90, é o mesmo, por isso que ele consegue fazer essas operações. E da mesma forma que a gente tinha o win lá nas listas, a gente também pode perguntar para um dicionário se existe algum valor aqui lá dentro, ele vai fazer essa pergunta nas chaves. Então, no caso, eu posso perguntar, tem sushi no cardápio ou tem pizza no cardápio?

**[05:34]** Ele me retorna false e true.

---

← [Quiz Listas – Pensando como um Programador (usando Python e IA)](../m02-aprendendo-os-elementos-da-programacao/as13-m02-a08-quiz-listas-pensando-como-um-programador-usando.md) · [Quiz Dicionários (JSON) – Pensando como um Programador (usando Python e IA)](../m02-aprendendo-os-elementos-da-programacao/as13-m02-a10-quiz-dicionarios-json-pensando-como-um.md) →
