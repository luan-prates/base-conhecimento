---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando seu Setup para Programação Python"
modulo: "Estruturando seu projeto"
aula: 1
titulo: "Importando arquivos com código – a variável __name__"
duracao: "06:57"
status: transcrita
conteudo_id: 691
video_id: "e49b5ba9-a994-4edc-8399-aa445dfa348a"
temas: []
---

# Importando arquivos com código – a variável __name__

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando seu Setup para Programação Python](../as22-criando-seu-setup-para-programacao-python.md) › [Estruturando seu projeto](as22-m05-estruturando-seu-projeto.md)

← [Quiz – Ambientes virtuais](../m04-ambientes-virtuais/as22-m04-a04-quiz-ambientes-virtuais.md) · [Estrutura do projeto e erros de importação](../m05-estruturando-seu-projeto/as22-m05-a02-estrutura-do-projeto-e-erros-de-importacao.md) →

Material: <https://drive.google.com/file/d/150By-AOXCjjxADwz7vYTFq3OQxC7JBNc/view?usp=sharing>

## Transcrição

**[00:00]** Então beleza galera, nessas aulas aqui eu quero falar um pouquinho pra vocês sobre estruturação de projetos. Não é um conteúdo sobre a melhor forma de estruturar projetos de Python, mas só alguns pequenos probleminhas que vocês podem ter quando vocês forem criando projetos com mais de um script e como é que vocês podem solucionar esses problemas. O primeiro problema que eu quero mostrar pra vocês é esse aqui, eu tenho no meu projeto dois scripts de Python, eu tenho script A e script B. O script B o que ele faz, ele define a variável x e ele depois printa x só pra gente exibir. Então se eu rodar ele aqui, vocês vão ver que aparece o valor 1, é o valor da variável x. Agora eu tô fora de qualquer ambiente virtual, eu tô rodando no global, mas isso não vai ser muito relevante pros conteúdos dessa aula. E aí o script A o que ele tá fazendo, ele tá importando aquela variável, aquela coisa importante que tá no script B e tá printando aqui o valor de x, é tal coisa.

**[00:50]** Então o que acontece quando eu rodo o script A, vejam que aparece a mensagem, mas também aparece esse 1 aqui em cima. E de onde veio esse 1? Ele veio desse print aqui do script B. Então o que acontece, sempre que a gente importa alguma coisa dessa forma aqui em Python, ainda que eu esteja pegando aqui só a variável x, o que o Python faz é ele abre o script e ele carrega todas essas linhas aqui em memória. Então ele tem que passar pelo script inteiro pra encontrar aquela variável que eu quero pra importar aqui no script A. E se ele passa em todas as linhas, quer dizer que ele passa pela linha de print e quando ele passa pela linha de print ele executa esse print. Então é por isso que tá aparecendo aqui embaixo esse valor 1. Claro que aqui é um exemplo bobinho, eu criei essa variável x igual a 1 aqui só pra demonstração, mas imaginem vocês se vocês tiverem aqui um arquivo bastante grande, com centenas de linhas, diversas funções, diversas coisas acontecendo, e vocês querem apenas um elemento daquele script para um outro script de vocês, e aí pode ser que tenham comandos de print e outras coisas que vão aparecendo conforme vocês vão só importando aquele valor lá.

**[01:55]** Inclusive se eu comentar essa linha aqui, esse script agora só faz a importação mesmo da variável x, eu executo aqui de novo o script A, é esse cara aqui que eu tô rodando, e é isso daqui embaixo que tá aparecendo, tá aparecendo o 1 em função desse print aqui do x. Então qual é a solução aqui? Bom, o que tá acontecendo é que esse print aqui é só uma forma de eu testar um pouco esse script, é só uma forma da gente explorar um pouco as variáveis, mas eu gostaria que ele fosse executado só quando eu rodar diretamente o script, quando eu apertar aqui um botão e rodar esse cara diretamente aqui, eu gostaria que esse print apareceria. E pra fazer isso eu quero falar pra vocês agora de uma outra coisa, não mais esse x, mas de uma variável de Python que é chamada de name, assim com dois underscores, então dois underscores name.

**[02:41]** Se eu rodar aqui o script B agora printando esse name, vocês vejam que o nome aqui vale main, então dois underscores main mais dois underscores no final. Só que se eu tiver rodando agora o script A, esse cara aqui da esquerda, vocês vejam que o valor do name agora é script B, ou seja, essa variável aqui vai ter o nome main quando eu estiver rodando aquele script, mas ela vai ter o nome do script quando eu estiver rodando de outro. Acho que vai ficar um pouco confuso, mas eu vou tentar explicar mais ou menos dessa forma aqui, olha só. name vale main quando o script roda diretamente. Vou aumentar aqui um pouquinho o espaço pra gente entender.

**[03:27]** E eu vou só desativar aqui os avisos do PyCharm só pra gente não ficar com esse monte de coisa estranha. Mas o que eu quero dizer aqui é que esse name vale main quando o script roda diretamente. E o name vale o nome do script quando ele é importado. Então é basicamente isso que acontece, vamos ver se eu consigo botar tudo isso aqui na mesma tela, mais ou menos assim. Então o que acontece aqui é que essa linha aqui vai aparecer main quando eu executar o script B diretamente. Mas quando eu só importar o script B e ele passar por essas linhas e passar por essa linha do print, o que vai ser printado vai ser o nome do próprio script aqui, que no caso é script B.

**[04:19]** Vou comentar essas duas linhas pra não dar nenhum erro e eu quero mostrar agora de novo isso pra vocês. Então eu vou rodar primeiro o B, vai printar main, apareceu aqui. E se eu rodar aqui o A, vai aparecer script B, além óbvio desse print que tá aqui dentro. Por que eu tô falando isso? Qual é o segredo aqui? O segredo é que eu posso valer desse fato aqui de que o script só vai valer main quando for ele mesmo que estiver rodando, pra rodar o código que eu não quero que rode no outro script quando eu importar algum valor aqui do script B. E a forma padrão de Python de a gente fazer isso é dessa forma aqui. If name == main, dessa forma aqui, aí eu rodo o que eu quero rodar aqui embaixo, no caso seria então print x.

**[05:07]** Então agora testando mais uma vez, se eu rodar o script B, aí o que aparece é esse valor 1, porque eu printei aqui esse x, porque isso daqui foi verdadeiro, porque esse nome aqui nesse caso foi main. Só que se eu passar agora pro script A e pedir pra rodar de novo, o que acontece é que não vai aparecer esse print aqui, porque ele importou esse x aqui assim, ele chegou até essa linha aqui e ele percebeu que isso daqui assim não é verdade, então o que vier aqui embaixo ele não vai rodar. Então essa é uma forma da gente ter ao mesmo tempo algum código que testa esse módulo que a gente tá trabalhando, mas sem que esse teste necessariamente rode quando a gente só estiver importando algum valor aqui em cima. De novo, o exemplo que eu usei é bastante bobinho só com esse x, mas imaginem vocês aqui que vocês têm então definição de diversas funções aqui, uma função, a função 2, a função 3, e aqui vocês gostariam de ter algum tipo de código que testasse, então de repente é um código que chama função, depois chama função 2, depois chama função 3, esse teste aqui assim só vai rodar agora da forma como tá se eu executar o script B diretamente, se um outro código qualquer quiser só importar essa variável x, ele vai importar, vai ver a definição de todas essas funções, vai chegar aqui embaixo e não vai rodar essa parte de baixo, que é exatamente o que a gente gostaria que acontecesse.

**[06:32]** Então essa é uma pergunta muito famosa em Python, o que significa esse if name igual a main, e agora vocês já sabem né, é só uma forma da gente ter para organizar um código que deve rodar naquele script quando a gente rodar diretamente, mas que não deve ser rodado quando alguma coisa daquele script for importada. Espero que a explicação tenha ficado claro, porque agora a gente vai passar para um probleminha um pouquinho mais complexo que esse na próxima aula. Até lá.

---

← [Quiz – Ambientes virtuais](../m04-ambientes-virtuais/as22-m04-a04-quiz-ambientes-virtuais.md) · [Estrutura do projeto e erros de importação](../m05-estruturando-seu-projeto/as22-m05-a02-estrutura-do-projeto-e-erros-de-importacao.md) →
