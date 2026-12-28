---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Aprendendo Python: Conceitos Básicos"
modulo: "Fundamentos de Python"
aula: 1
titulo: "Como vamos aprender Python?"
duracao: "04:54"
status: transcrita
conteudo_id: 1446
video_id: "02345d40-065b-4659-b8a7-e5bcc62ce395"
temas: []
---

# Como vamos aprender Python?

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Aprendendo Python: Conceitos Básicos](../as21-aprendendo-python-conceitos-basicos.md) › [Fundamentos de Python](as21-m01-fundamentos-de-python.md)

[Criando nosso primeiro script](../m01-fundamentos-de-python/as21-m01-a02-criando-nosso-primeiro-script.md) →

Material: <https://drive.google.com/file/d/1oZwIEIHWJmmrgWn85AOYGhsd9M4pR-yp/view?usp=drive_link>

## Transcrição

**[00:00]** Bem-vindos ao curso de Python básico da Asimov Academy. Nesse curso, a gente vai focar em aprender a linguagem Python. O curso vai passar por todos os principais conceitos que os programadores usam diariamente quando eles programam código em Python. Cada aula vai introduzindo algum conhecimento novo. Então, dessa forma, a gente vai construindo pedacinho a pedacinho, passo a passo, mesmo que vocês estejam começando do zero. Em alguns momentos no meio do curso, a gente incluiu alguns desafios no formato de vídeo para vocês irem praticando e entendendo o que vocês estão fazendo, de forma que vocês consigam revisar o conteúdo que vocês forem aprendendo ao longo do curso. Os enunciados dos desafios também vão estar disponíveis no material de aula, junto com as resoluções de cada um dos desafios, caso vocês tenham vontade de olhar e entender como é que dá para fazer cada um deles.

**[00:47]** Dito isso, eu peço, eu reforço o pedido para vocês não tentarem olhar diretamente os desafios, pelo menos não sem antes tentar resolver eles. Por que eu falo isso? Porque já é um consenso entre os programadores que a melhor forma de a gente aprender a programar é tentando. A gente precisa tentar, precisa insistir, precisa tentar de novo, precisa voltar no código, precisa procurar um recurso. No caso aqui do curso, vocês podem voltar nas aulas anteriores, tentar entender o que está acontecendo, voltar de novo para os desafios. O aprendizado de programação depende muito, muito da prática. Na verdade, isso é válido para muitas coisas, mas programação, sobretudo, é uma questão de praticar. Então, se vocês estão com dificuldade, voltem, pratiquem mais, que eu garanto que vocês vão melhorar no nível de programação de vocês. Vocês podem também utilizar os comentários, ou então a nossa própria comunidade, onde as pessoas ficam trocando informações relacionadas à programação.

**[01:37]** Mas lembre-se também que parte do processo de aprendizado é conseguir encontrar as respostas por vocês. Então, especialmente para quem é autodidata, isso é muito comum, a gente ir procurando por respostas, seja no Google, seja perguntando para o chat de EPT. E isso é uma habilidade muito, muito importante dentro de programação. A gente sempre diz que os melhores programadores não são necessariamente os caras que decoram tudo, que sabem tudo, que conhecem todas as funções, todos os nomes. Os bons programadores, na realidade, são as pessoas que conseguem ir atrás das respostas. Então, ele pode não saber exatamente, pode não lembrar como é que se faz aquela coisa, mas ele consegue rapidamente procurar no material dele, procurar pelo Google, procurar a resposta e consegue entender ela e implementar no código dele. Bom, e para começar um pouquinho o conteúdo, como é que a gente, de fato, escreve um código em Python?

**[02:23]** Tudo começa, na realidade, com um código fonte. Então, aqui assim tem um exemplo de um arquivo de código fonte, cada uma dessas linhas aqui são instruções de Python que vocês estão vendo, e isso está tudo dentro de um programa específico para escrever código em Python. Esse programa, aqui assim, é chamado de uma IDE. IDE é um ambiente configurado especificamente para a gente desenvolver código, não só de Python, mas de outras linguagens também. No caso dessa daqui, é uma IDE específica para Python, chamada PyCharm, bastante famosa. Outra IDE muito famosa é VSCode, que essa é a outra que eu estou mostrando aqui para vocês, mas vocês podem imaginar que para quem está iniciando, aqui está cheio de botões, cheio de opções, configurações, que fica um pouquinho complicado quando a gente está iniciando nossos códigos em Python. Então, tem muitas opções, elas são ótimas quando a gente está no nível mais avançado, mas eu acredito que para quem está começando, pode ser que acabe confundindo um pouco mais do que ajudando.

**[03:12]** Por isso, a gente vai começar aprendendo com uma outra IDE, que é um pouco mais simples, chamada Moo, e na próxima aula, a gente vai passar para o passo de instalação e começar a desenvolver código a partir dela. Ah, mas eu já sei usar o VSCode. Ah, mas eu já quero sair fazendo com PyCharm para entender como é que funciona. Não tem problema, vocês podem acompanhar o conteúdo do curso com a IDE que vocês quiserem, com o programa que vocês quiserem, que vai funcionar da mesma forma. Claro, alguns botões, algumas configurações podem ser um pouquinho diferentes, mas a base mesmo, o conteúdo, vai funcionar em qualquer um dos programas, não tenha dúvida. E se vocês quiserem muito aprender a usar a ferramenta profissional, a gente tem ou vai ter mais cursos no futuro falando especificamente da questão de IDE, dos programas, como é que roda, como é que instala, possivelmente no momento que vocês estão assistindo esse vídeo, já existe o curso na plataforma, então eu sugeriria para vocês deixarem isso para um passo posterior, começar aprendendo mais Python mesmo, para depois se voltar para a questão um pouquinho mais profissional, por assim dizer.

**[04:05]** Uma analogia que eu acho que serve muito aqui, é a gente pensar em um carro que é altamente tecnológico, ele pode ser muito bom, pode ter um monte de botões, um monte de luzinhas, um monte de coisas adicionais que são muito práticas, muito úteis, mas se a pessoa nunca dirigiu um carro, se ela nunca sentou no volante, pode ser que ela não vai entender a utilidade de todos aqueles botões, todas aquelas luzinhas, todas as coisas que são muito práticas, e em alguns casos pode até confundir, porque a pessoa pode achar que aquela é a forma normal do programa funcionar, mas na realidade é uma coisa que ela nem imaginaria, de repente é o freio de mão que quando a pessoa estaciona o carro já engata automaticamente, a pessoa nem sabe que existe freio de mão, e depois quando vai pegar outro carro, pode ser que ela tenha algum problema em função disso. Mas chega de conversa, vamos passar então agora para os primeiros passos em Python com a IDE MUL, vamos lá.

---

[Criando nosso primeiro script](../m01-fundamentos-de-python/as21-m01-a02-criando-nosso-primeiro-script.md) →
