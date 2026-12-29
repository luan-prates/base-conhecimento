---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Input, Output e artefatos no Workflow"
aula: 4
titulo: "Criação de Output no Job"
duracao: "10:27"
status: transcrita
conteudo_id: 909
video_id: "177394ab-8fb1-42dd-92e1-446e73268dc6"
temas: []
---

# Criação de Output no Job

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Input, Output e artefatos no Workflow](dp07-m07-input-output-e-artefatos-no-workflow.md)

← [Gerenciamento de Output](../m07-input-output-e-artefatos-no-workflow/dp07-m07-a03-gerenciamento-de-output.md) · [GitHub Artifact](../m07-input-output-e-artefatos-no-workflow/dp07-m07-a05-github-artifact.md) →

## Transcrição

**[00:00]** Bom, legal. Então agora que você sabe como trabalhar com o Output a nível de Action, transitar as informações em Actions, vamos entender agora como fazer isso a nível de Job, fazer com que o Job retorne ali no Output, que eu tenha os resultados a nível de Job, para poder transitar informações entre os meus outros Jobs. Lembrando que o que a gente fez antes foi só a nível de action. Então vamos lá, vamos fazer agora aqui a nível de job. E para fazer isso, para você declarar aqui o output no job, você deve vir aqui no próprio job e declarar o output aqui nele mesmo por exemplo aqui ó eu tenho o output na que junto com o meu ronzon no mesmo nível aqui do ronzon e dos steps onde eu tenho a declaração do meu job eu posso gerar aqui ó o meu output né E aqui eu posso ter vários output por exemplo output Shell certo E aí eu consigo dizer que esse output aqui o output Shell ele é representado eu vou pegar esse ó da minha action random e aí eu digo aqui ó você vai pegar isso do meu steps opa dos meus steps ponto exemplo output esse primeiro aqui ponto outputs.actionrandom Deixa eu pegar ele daqui.

**[01:45]** Certo? E aqui eu declarei um output a nível de job. Que no caso vai se chamar output shell. E eu vou criar outro aqui que vai ser o meu output generate. Deixa eu copiar aqui o texto para ficar mais fácil. Aqui, generated password. E aí, eu vou pegar aqui esse valor aqui do meu output. Certo? Esse valor aqui do output de senha. E vou colocar aqui. Só que agora, o que vai acontecer? Esse meu job aqui, ele gera um output. Ele tem aqui um output. E aí eu posso pegar o output desse job e consumir em um outro job.

**[02:32]** Então, por exemplo, eu posso pegar aqui e botar exibindo valores. Vou botar aqui exibindo valores. E aí eu vou colocar aqui, é claro eu tenho que colocar que ele depende desse job aqui porque se executar em paralelo, eu não vou pegar essa informação, então ele vai depender aqui desse meu job anterior vou colocar aqui o runs on como Ubuntu latest né que é o que eu vou utilizar aqui para executar o meu job e aí eu vou colocar aqui na os meus steps é no caso aqui eu vou botar um só colocando aqui o nome e vou botar aqui certo do gerando outputs e aí aqui eu vou pegar aqui o meu valor de Output Só que agora o caminho é diferente

**[04:12]** Aqui eu peguei pelos Steps, certo? E como agora eu vou pegar de um Job Eu vou utilizar o Needs Eu vou utilizar o contexto Needs E aí eu pego o needs, o nome do meu job Gerando output Ponto outputs E eu pego ali o nome do output Que vai ser o output shell Dessa forma aqui E aí eu posso botar aqui um outro comando Aqui embaixo Que vai ser o echo output password e aí aqui eu vou ter o meu output generated password dessa forma aqui ah Fabrício mas putz pra que que você fez isso porque que você não pega aqui direto né da action não pega aqui a variável direto né da Action não pega aqui a variável direto da Action porque dá ruim se eu mostrar aqui para você ó eu vou botar aqui seguindo essa ideia não vou colocar aqui a lá e já dá erro ele diz ó não consigo acessar esse cara né se eu tentar pegar aqui ele já dá ruim lá e Esse cara é inválido. Então, quando eu preciso trabalhar aqui no mesmo job, eu posso transitar o output utilizando o contexto de ação, o contexto de action aqui pelos steps.

**[05:36]** Quando eu quero transitar os valores entre os jobs, cara, eu tenho que fazer dessa forma. Eu tenho que declarar o output aqui no meu job para poder pegar o valor aqui no outro job, certo? Isso é muito importante. Lembrando que os jobs são independentes. Cada job é executado em um ambiente individual. Então, é importante ter isso em mente. Se você quer transitar parâmetros entre os jobs é importante você definir corretamente aqui o teu output você vê que nem funciona então agora vou botar aqui alt job fecha aqui adiciono commit vamos lá actions actions vou atualizar aqui a não vou executar aqui na run workflow e aí a gente vai ver aqui o resultado aqui ó exemplo workflow gerando output opa que que deu erro aqui a gerando o output qual foi o erro deixa eu ver aqui o que que aconteceu aqui que eu fiz de errado gerando a senha senha deixa eu ver aqui eu acho que eu fiz eu devo ter feito alguma coisa de errado aqui password exibindo aqui a princípio tá ok

**[07:29]** generated password outputs password vai que aconteceu aqui qual foi o erro deixa eu ver linha 1 vai esquisito gerador de senha exibindo output acho que pode ter sido aqui o carácter o carácter que ele está exibindo vamos gerar aqui de novo vamos ver aqui vamos ver se foi isso vamos ver se foi isso vamos ver vamos lá gerando a senha é foi o cara até que gerou na senha aqui ó aqui agora gerou de boa e aí agora se você aqui, eu estou executando aqui o job.

**[08:30]** Ele vai pegar o meu output shell e aqui o meu password. Então, o erro anterior foi por conta do carácter que ele tinha gerado. Certo? E por conta do echo lá que eu botei para ele executar. E aqui, funcionou de boa. Ele mostrou aqui o meu número randômico, mostrou aqui a senha, eu exibi aqui os dois, e aqui, eu pegando os valores no outro job, aqui pegando aqui e exibindo, vou executar aqui pela última vez, pra gente ver esse cara funcionando beleza, executa aqui de novo ele vai mostrar aqui exemplo o for output executando por sfsv sala fsv aula aqui ó gerou output de novo aqui ele vai pegar o mesmo valor que gerou aqui e vai exibir aqui no meu job deixei terminar a beleza aqui ó exibindo os outputs gerando output gerou aqui, aqui o da senha e aí, beleza, certo?

**[09:48]** Então, é assim que a gente trabalha com o output a nível de job, a nível de actions. Quando você quiser pegar ali no mesmo job, e aí você vai declarar os outputs e vai pegar ali de uma action para outra quando você quiser passar esses valores a níveis de job você vai ter que declarar o output no job e da onde vai vir esse output que no caso vai vir de alguma action certo então é assim que você deve trabalhar com o output agora vamos ver como trabalhar com artefatos como trabalhar com artefatos no GitHub actions

---

← [Gerenciamento de Output](../m07-input-output-e-artefatos-no-workflow/dp07-m07-a03-gerenciamento-de-output.md) · [GitHub Artifact](../m07-input-output-e-artefatos-no-workflow/dp07-m07-a05-github-artifact.md) →
