---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando seu Setup para Programação Python"
modulo: "Entendendo e configurando IDEs"
aula: 1
titulo: "O que são IDEs"
duracao: "04:59"
status: transcrita
conteudo_id: 1018
video_id: "c9a1fb5a-f2e8-401c-be99-3bd2080a0da9"
temas: []
---

# O que são IDEs

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando seu Setup para Programação Python](../as22-criando-seu-setup-para-programacao-python.md) › [Entendendo e configurando IDEs](as22-m03-entendendo-e-configurando-ides.md)

← [Quiz – Instalação do Python](../m02-instalando-python-em-todos-os-sistemas/as22-m02-a08-quiz-instalacao-do-python.md) · [Instalando e configurando o VS Code](../m03-entendendo-e-configurando-ides/as22-m03-a02-instalando-e-configurando-o-vs-code.md) →

Material: <https://drive.google.com/file/d/150By-AOXCjjxADwz7vYTFq3OQxC7JBNc/view?usp=sharing>

## Transcrição

**[00:00]** Nessa aula eu quero apresentar para vocês a ideia e a utilidade de IDEs. As IDEs são programas desenvolvidos especialmente para a gente escrever código. O nome vem de Ambiente de Desenvolvimento Integrado, que em inglês seria Integrated Development Environment, que forma o IDE. Então eles não são programas estritamente necessários para a gente executar código em Python. Como a gente já viu nas aulas anteriores de instalação, a gente consegue muito bem executar Python utilizando o terminal, escrevendo um script em qualquer editor de texto simples e simplesmente acessando a pasta e executando com o comando Python. Mas dito isso, as IDEs têm tantos recursos e elas facilitam tanto a vida de quem desenvolve código que é muito comum que as pessoas utilizem porque é muito mais fácil trabalhar com elas.

**[00:47]** Dependendo do ambiente em que vocês estiverem desenvolvendo o código, se vocês estiverem trabalhando em um servidor que você só tem acesso por linha de comando, aí pode ser que seja necessário utilizar o terminal para usar o comando Python, usar algum editor de texto simples para conseguir escrever o código lá, e aí talvez vocês realmente estejam limitados e não consigam utilizar IDEs. Mas em todos os outros casos, nos outros momentos, no computador de vocês, vocês provavelmente conseguem rodar elas sem problemas. Então nas próximas aulas eu vou mostrar para vocês algumas IDEs e como é que a gente usa elas, mas só para ter uma ideia do que uma IDE tem, aqui assim eu tenho uma tela que é a IDE PyCharm e eu quero mostrar para vocês alguns dos elementos que estão aqui nessa tela. Então aqui na esquerda a gente tem os arquivos do projeto, então tem toda a estrutura de pastas aqui assim, subpastas, eu posso acessar qualquer um desses arquivos.

**[01:36]** No momento que eu clico em um arquivo aqui assim vocês vejam que ele já abre aqui no meio, então essa sessão do meio aqui assim é o editor de texto, eu posso vir aqui assim e ir adicionando mais código, modificando coisas. E vocês vejam também que geralmente são programas que já tem uma estilização um pouquinho mais bonita, eles já deixam o texto com uma corzinha, o que nos ajuda não é só por questão estética, mas ajuda às vezes a entender o que cada parte do código é, vocês vejam que conforme eu vou passando o cursor aqui em cima ele vai às vezes dando algumas dicas, vai completando, vai mostrando de onde vem alguma função, alguma coisa assim, enfim, tem bastante utilidade aqui dentro. E muitas vezes os editores de texto dão alguns avisos, dão algumas anotações, dizem para a gente antecipadamente que assim vai dar um erro desse tipo, que assim tem que cuidar com esse tipo de coisa que está fazendo, ele já consegue analisar o código mesmo antes da gente rodar e nos ajudar um pouco a trabalhar de forma mais efetiva.

**[02:27]** Essa parte do meio aqui que é o editor de texto propriamente dito, eu consigo abrir vários arquivos, consigo trabalhar eles em aba, tem algumas ideias que permitem aqui a gente dividir ao meio e trabalhar com duas colunas, por exemplo, para ir olhando em dois arquivos ao mesmo tempo. Aqui embaixo vocês vejam que tem um terminal, então um terminal igual ao cmd, eu posso usar os mesmos comandos, aqui eu estou em Windows, dei o comando dir, apareceu aqui o resultado. Aqui a gente tem um console de Python aberto, então eu posso utilizar ele para fazer algum tipo de código rápido, 1 mais 2, ele vai dar o resultado aqui em cima, eu poderia copiar a parte do código que eu tenho interesse de rodar, colar ele aqui embaixo e ver qual é o resultado, para ver se eu estou fazendo a coisa certa, sem precisar executar todo o script que está aqui em cima. Tem uma aba aqui do lado que eu nem estou usando no caso nesse projeto, mas é toda a parte aqui de Git e GitHub, onde eu consigo deixar versões do código salvas, eu conseguiria ter acesso aqui, entender o que está acontecendo, se é um projeto que tem mais gente colaborando, conseguiria ver o que as pessoas estão fazendo, qual o código que elas estão modificando.

**[03:28]** E além disso, ideias são altamente configuráveis, por exemplo, aqui no PyCharm eu posso pegar esse comando aqui assim, passar aqui para baixo, então eu quero que fique assim, posso fechar essa aba aqui, posso abrir de novo o terminal aqui assim, expandir ele para cima, passar ele, por exemplo, pegar ele aqui assim e passar aqui para a direita, porque eu acho que fica melhor aqui assim, dividindo a tela nesse lado. Então, são bastante configuráveis para que a gente consiga ter exatamente a forma que a gente quer para desenvolver o código. E claro, não poderia faltar, tem botões aqui em cima para executar e até para debugar o código, a gente vai ver um pouquinho mais para frente como é que se faz isso, mas no momento que eu clico aqui assim, ele vai executar o arquivo, já roda aqui no terminal, já mostra todos os resultados para mim, eu posso pausar a execução aqui assim, posso fechar aqui do lado. Então, é um programa que nos ajuda muito, a gente não precisa ficar pensando tanto agora em terminal, tanto naquelas questões mais de detalhe, eu posso simplesmente utilizar aqui pela interface e me ajuda bastante.

**[04:23]** É claro que agora que a gente sabe como é que instalar, sabe como é que as coisas acontecem lá no terminal, as coisas começam a fazer mais sentido na hora que a gente tem um programa poderoso desses daqui assim. Se a gente chega direto numa IDE que tem muito botão, muita configuração, às vezes a gente pode ficar perdido sem entender o que está acontecendo. Por isso que é interessante a gente partir bem do básico, entender como é que instala, o que é um CMD, o que é o terminal, quais são os comandos, porque agora as coisas começam a ficar um pouquinho mais complexas, mas ao mesmo tempo vão ficar um pouquinho mais ágeis para quem entende o que está acontecendo. Então, vamos seguir para a próxima aula, onde eu vou instalar e mostrar para vocês como é que se usa o VS Code. Até lá.

---

← [Quiz – Instalação do Python](../m02-instalando-python-em-todos-os-sistemas/as22-m02-a08-quiz-instalacao-do-python.md) · [Instalando e configurando o VS Code](../m03-entendendo-e-configurando-ides/as22-m03-a02-instalando-e-configurando-o-vs-code.md) →
