---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Ambiente de Execução do Workflow"
aula: 5
titulo: "Variáveis"
duracao: "08:04"
status: transcrita
conteudo_id: 904
video_id: "6812cc06-168d-4c36-9908-a962ee10e7ec"
temas: []
---

# Variáveis

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Ambiente de Execução do Workflow](dp07-m06-ambiente-de-execucao-do-workflow.md)

← [Contextos](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a04-contextos.md) · [Secrets](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a06-secrets.md) →

## Transcrição

**[00:00]** Até agora você viu sobre variáveis de ambiente, viu sobre contexto, mas tem um ponto muito importante aqui. O contexto, eles são informações que o próprio GitHub dá para a gente. Aquela que a gente viu também que tem o contexto de Envy, vão ter outros contextos que a gente pode especificar, mas basicamente são informações do GitHub e separadas ali em objetos. Nós vimos também as variáveis de ambiente, onde eu especifico ali o escopo no meu próprio workflow, mas eu também tenho o conceito de variável. E qual é a diferença entre variável de ambiente que eu especifico ali no meu workflow e a variável? A variável, ela é definida em outros escoposos do meu repositório e também da minha conta.

**[00:47]** Eu consigo especificar uma variável que vai ser abrangida, vai ter o escopo de todo o meu repositório. Então, vários workflows que eu crio no meu repositório, eu posso utilizar essa variável. Ela é diferente da variável de ambiente por conta disso. Quando a gente fala de variável de ambiente, a gente está falando sobre criação de variáveis só no escopo, no máximo do workflow. E quando eu trabalho com variáveis específicas, eu estou trabalhando com a nível de repositório ou até a nível de organização se eu tiver ali uma organização a minha empresa eu posso criar variáveis que vão ser utilizados em todos os repositórios em todos os workflows da minha organização e aí como é que eu faço para criar uma variável eu posso como eu disse criar variáveis a nível de repositório e a nível de escopo. Então, a gente vai ver como fazer isso aqui agora.

**[01:47]** Para trabalhar com nível de repositório, eu vou vir aqui no meu repositório, no caso aqui o meu aula variáveis, vou vir aqui em settings e vou vir aqui em security, secrets and variables. A gente usou no capítulo anterior para trabalhar com secrets, mas aqui a gente vai trabalhar com variáveis eu venho aqui em action e eu tenho aqui ó secret e eu tenho também variables então eu posso trabalhar a nível de repositório e também a nível de ambiente ambiente é um tópico que a gente vai ver mais na frente então eu não vou abordar aqui a gente vai trabalhar só com variáveis a nível de repositório então eu vou ver aqui vou criar um repositório uma variável a nível de repositório e eu vou chamar aqui de var underscore context certo e vou botar aqui um valor qualquer vou botar aqui valor XPTO XPTO beleza vou adicionar aqui a variável e ele vai criar aqui para mim de novo que que acontece aqui eu posso é deletar aqui a variável atualizar e eu tenho o valor dela aqui tá então toda vez que eu crio uma variável a nível de repositório ou a nível de organização eu consigo verificar aqui o valor antes de trabalhar com ele na minha pipeline e pra pegar esse valor aqui na pipeline o que eu vou fazer eu vou vir aqui em actions certo vou editar aqui ou melhor vou vir aqui no meu código vou editar aqui, ou melhor, vou vir aqui no meu código, vou editar, deixa eu abrir aqui o editor, e a gente vai fazer aqui o seguinte, eu vou vir aqui e vou pegar o valor, deixa eu botar aqui,

**[03:37]** eu posso vir aqui e adicionar aqui em vars, botar aqui um objeto aqui, eu vou até adicionar ele aqui também posso botar ele aqui o contexto de vars certo? e aí a gente vai pegar ele aqui vars cadê aqui no caso o runner, eu vou botar aqui vars e aí eu vou imprimir aqui ou eu posso também exibir dessa forma aqui pegando aqui o na minha action e executando dessa forma aqui utilizando a expressão também aqui vou botar aqui entre aspas e aí aqui eu declaro a expressão onde eu pego aqui o vars e coloco lá o nome da minha var da variable que eu coloquei deixa eu ver aqui no repositório lembrar aqui qual foi o valor que eu coloquei, secrets variables, aqui no caso vou trabalhar com variables, aqui vars context, e aí eu coloco aqui, dessa forma aqui, beleza? Ah beleza, ele está criado lá. É variáveis de Rapple. Aí eu adiciono, dou um commit e aí beleza. Acesso aqui, vamos executar aqui e agora a gente vai ver aqui as informações. Vamos executar, cadê?o aqui run workflow action coloco aqui e aí beleza pego aqui os contextos

**[05:34]** ele vai mostrar aqui ó e ele vai mostrar inclusive aqui ó o valor da variable da minha variable declarada aqui ó valor xpto e eu eu tenho aqui o contexto também listando todos, que no caso só tem um que eu adicionei. Aqui no caso, eu declarei a nível de repositório. Qualquer workflow aqui do meu repositório aulas variáveis vai poder acessar esse cara, mas eu posso também criar a nível de organização onde toda minha organização vai poder colocar aí variáveis e acessar de qualquer repositório no meu caso aqui eu tô utilizando uma conta pessoal que não tem organização mas eu vou fazer o seguinte eu tenho aqui a minha conta pessoal que tem algumas organizações vinculadas, certo?

**[06:31]** e aí aqui a minha conta pessoal, deixa eu pegar aqui, ó deixa eu pegar aqui eu tenho aqui, ó, algumas organizações no caso aqui, ó, o Cubedev eu vou entrar aqui no kubedev e eu posso vir aqui nessa minha organização vir aqui em settings vir aqui em security e aqui eu tenho também Secrets and Variables e aí eu venho aqui em actions e eu posso especificar variáveis aqui também e aí eu crio botar aqui teste var e aí eu coloco aqui o valor valor XPTO e aí salvo adiciono ele vai mostrar aqui para mim eu posso inclusive botar o escopo aqui ó qual vai ser o tipo de o tipo de acesso aqui aos repositórios?

**[07:27]** Se vai ser em repositório público, privado, selecionar aqui os repositórios, eu posso colocar aqui qual repositório pode ter acesso. Então eu posso colocar variáveis a nível de organização ou a nível de repositório. É importante você entender o seguinte, quando a gente trabalha com variáveis, eu estou colocando aqui o dado, eu estou colocando a informação exposta. Então dados sensíveis eu não recomendo que você utilize aqui. Você vai utilizar os Secrets para isso que a gente vai ver agora.

---

← [Contextos](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a04-contextos.md) · [Secrets](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a06-secrets.md) →
