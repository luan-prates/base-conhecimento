---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 15
titulo: "Finalizando Refatoração Piloto"
duracao: "08:20"
status: transcrita
conteudo_id: 18125
video_id: "02d9a106-de9d-4a92-8756-2e85a0ed7d78"
temas: []
---

# Finalizando Refatoração Piloto

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Testando Refatoração Até Desaparecimento no Gráfico](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a14-testando-refatoracao-ate-desaparecimento-no.md) · [Conferindo Saída da Zona de Dor](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a16-conferindo-saida-da-zona-de-dor.md) →

## Transcrição

**[00:00]** Bom, pessoal, o Handoff foi feito e ele escreveu aqui, né? Num arquivo temporário. E ele traz um ponto aqui, ó. Armadilha número 1 destacada, né? O suporte DB .ts depende das referências atuais. Toda rede de segurança quebra se o reset não for escrito junto. Sequência TDD verificação e tal. E aqui ele coloca assim, Skills sugeridas, brainstorming, writing plans, TDD. Verification before completion e commit, tá? Ele sugeriu essas skills porque são skills que eu tenho aqui do Cloud Code na parte de superpowers e esse brainstorming provavelmente ele vai querer fazer perguntas, como se fosse uma forma de como que eu trabalho, porque é uma operação mais complexa de forma geral para ele fazer tudo isso, tá?

**[00:53]** Eu vou agora, nesse momento, eu vou limpar, tá? E eu vou colocar a partir do, que é o Handoff, faça a refatoração do componente. Eu vou colocar somente dessa forma aqui, era o componente do banco de dados que eu tinha falado? Acho que era, né? Era o de Database, do componente conforme o documento. Documento. Vamos lá, vou dar um Enter aqui. E vamos ver o que ele vai trazer aqui para a gente.

**[01:41]** Eu poderia ter sido mais específico aqui, mas eu fiquei curioso, inclusive, como ele sugeriu skills. Vamos ver se ele vai trazer essas skills automaticamente aqui para mim e carregar. Então, como é uma refatoração em risco, ele está aqui falando em relação às skills que talvez... Faça sentido ali para ele. E por que é alto risco? Porque tem 17 caras, eu acho, que usam ele. Quantos caras? Deixa eu olhar aqui enquanto ele está correndo. Database. São 17 caras que dependem dele. Então, se tem 17 caras que dependem desse cara diretamente, a gente tem que ter a nossa interface e depois mudar os 17 caras apontando para a interface e ajustar com ele.

**[02:30]** Ou seja, tem bastante gente. Pelo menos 17 arquivos ali que têm que ter uma mudança ali mais forte. Então, acho que isso aí é um aspecto mais grave, vamos dizer assim, porque é uma operação de realmente alto risco. E por isso que ela é alto risco, né? Porque tem muita gente dependendo dela e o sistema chegou a ficar assim. Eu recomendo que em algum momento, se você for fazer algo parecido, gerar um gráfico parecido com esse, né? você vai começar a perceber como que é complexo e arriscado, muitas vezes, mexer em classes estáveis dessa forma, concretas, e por isso que isso dá uma insegurança muito grande. Então, por isso que eu comecei ali pelos testes, para eu ter uma rede mínima de segurança, para que quando eu faço alterações nessas outras classes, eu tenha certeza de que elas vão funcionar. Por outro lado, vão ter testes que vão ter que ser alterados por conta disso aí também, tá?

**[03:33]** Então, agora ele está pensando, vamos aguardar aí para ver o que ele faz. Bom, pessoal, e agora ele foi fazendo as contas dele aqui, Ele entrou num modo brainstorming aqui, e aqui ele tá perguntando, olha... A meta do database é ser menor que 0.3, do jeito que a métrica é calculada em relação ao número de abstrações e interfaces por arquivo. Agora eu tenho que escolher, que ele está trabalhando, qual é a melhor forma de eu trabalhar com isso. Eu posso criar uma única interface com banco de dados, meio que gorda, ou seja, um arquivo que vai receber uma interface de 17 caras e vai virar uma abstração estável num canto bom, ou... Eu posso criar repositórios por agregado e cada serviço vai depender só dela. Ou seja, ou eu vou ter um arquivo único gigante, ou eu vou ter vários arquivos com dependências mais colocadas.

**[04:28]** Então, aqui é o ISP, Interface Segregation Principle, em relação ao SOLID. Então, eu vou colocar esse cara aqui para ir em repositórios por agregados. Aqui ele coloca em relação a funções. Vários consumidores não são classes como construtor, sales, etc. Para o CA migrar para o concreto, para a abstração, ele tem que importar esse cara. Então, eu tenho que converter esses caras para classes injetadas. Eu não vou deixar esses caras virarem suas funções. Vou dar um enter agora aqui e vamos aguardar esse camarada rodar todo esse processo aqui com a gente. Pelo jeito... Eram perguntas realmente totalmente coerentes, né? Porque se você vai mudar 17 caras, você tem que ter essas interfaces funcionando.

**[05:16]** Eu mandei ele trabalhar no padrão repositório, mas vamos nessa agora pra ver como é que ele vai trabalhar. Vamos aguardar e aí vamos ver o resultado final. Bom, pessoal, ele terminou aqui o processo. Eu não analisei o código, mas só pra você saber, basicamente, o que ele acabou fazendo foi... Como tinha muita dependência e muita coisa, a gente estava falando, eu acho que 17 componentes, né? Então, a gente estava falando de algo, de uma refatoração que não é trivial, mas era um piloto para a gente tentar entender como que aquele gráfico, ele acaba mudando ali ao longo do tempo, né? Então, basicamente, ele fez até uma pergunta, como que eu queria fazer?

**[06:04]** Criar uma única interface e nessa interface... Todo mundo ia acessar esse arquivo com seus contratos, o que não é legal. Ou ele falou se eu não queria criar, na realidade, interfaces por agregados. Eu não estou querendo falar muito, inclusive, de Domain-Driven Design ou qualquer coisa desse tipo, mas, basicamente, ele cria uma interface onde eu posso criar classes concretas que conseguem... falar com o mundo externo, nesse caso com o banco de dados. Então existe um padrão de repositório ou qualquer coisa desse tipo, Né, então basicamente ele focou muito no ISP, Interface Segregation Principle, do SOLID, tá, Lembrando, tá galera, isso aqui não é um curso pra te ensinar SOLID, Isso não é um curso pra te ensinar arquitetura no aspecto de como programar, mas aqui O nosso foco é entender principalmente aqui sobre acoplamento, E, obviamente, quando a gente fala disso, A gente invariavelmente tem que falar desses tipos de termos.

**[07:11]** Então, eu não sei o nível de conhecimento que você tem em relação a esses aspectos de abstração ou até mesmo padrões de acesso, design patterns, etc. Mas o importante é que a gente entenda o que aconteceu durante todo esse processo. Aqui, no final, no final das contas, ele fez, ele criou uma especificação, Um plano ele mesmo, utilizando algumas skills que ele tem, superpoder, Aqui que ele chama, mas isso aí é independente. Eu poderia pedir, Eu poderia ter as minhas skills, os meus métodos, o meu foco aqui não está... Na realidade, no processo de refatoração, Na skill que eu vou utilizar para refatorar. Meu ponto está aqui, é para a gente entender o quanto a minha refatoração, por exemplo, Pode afetar a forma de como eu vejo o nível de acoplamento aqui na minha aplicação, ok?

**[08:06]** Então, no próximo vídeo, a nossa ideia é ver como é que ficou esse nosso... Gráfico e o que essa refatoração acabou nos ajudando durante todo esse processo, Beleza? Então, vamos nessa!

---

← [Testando Refatoração Até Desaparecimento no Gráfico](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a14-testando-refatoracao-ate-desaparecimento-no.md) · [Conferindo Saída da Zona de Dor](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a16-conferindo-saida-da-zona-de-dor.md) →
