---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Introdução"
aula: 6
titulo: "Test driven development"
duracao: "08:50"
status: transcrita
conteudo_id: 14879
video_id: "4638e88f-d567-4717-8d4c-9e2de35f8eb7"
temas: []
---

# Test driven development

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Introdução](f410-m02-introducao.md)

← [Pirâmide de testes e sistemas legados](../m02-introducao/f410-m02-a05-piramide-de-testes-e-sistemas-legados.md) · [Principais dificuldades do TDD](../m02-introducao/f410-m02-a07-principais-dificuldades-do-tdd.md) →

## Transcrição

**[00:00]** Bom, pessoal, chegou a hora agora de a gente falar sobre TDD, Test Driven Development, tá? Esse é o objetivo aqui do nosso curso. Então, vamos falar um pouquinho e entender principalmente o contexto de onde o TDD nasceu, tá? Então, é o seguinte, o TDD é considerado uma metodologia ágil, tá? E, assim, hoje em dia, às vezes a gente fala sobre agilidade, metodologia ágil, parece algo tão arroz com feijão, tá? Mas saiba que lá pra década de 2000 e pra trás, desenvolver software era muito chato, era muito difícil, era estressante e as empresas tinham problemas claros de poder crescer, principalmente porque a área de desenvolvimento de software não podia acompanhar.

**[00:55]** Na realidade, o que acontecia era uma inversão. As empresas tinham que se adaptar aos produtores de software para conseguirem operar. Se você perceber nos dias de hoje, é um pouco diferente. A empresa que precisa inovar, ela traz uma necessidade e às vezes é totalmente diferente das concorrentes dela e a área de desenvolvimento desenvolve especificamente aquela solução. Por muitos anos, o desenvolvimento de software não era assim. As empresas, grandes partes delas, elas operavam da mesma forma. Sabe por quê? Porque normalmente elas contratavam as mesmas empresas para fazer a gestão.

**[01:45]** Olha que muito louco, empresas diferentes operando da forma muito parecida. E isso acontecia por quê? Porque era difícil desenvolver software. Eu gerava as minhas especificações por seis meses, mandava para o desenvolvimento de software, software demorava um ano para ficar pronto, quando ia pro ar a empresa já tinha mudado a regra de negócio, o modelo de negócio voltava tudo pra trás a gente chamava muito isso de waterfall o desenvolvimento em cascata uma parte tinha que ficar totalmente pronta pra outra parte poder agir, e quando chegava no final já não atendia mais o cliente então, o TDD ele veio junto como metodologias que visavam agilizar o processo de desenvolvimento de um software, junto com o processo da engenharia de um software.

**[02:38]** Então, isso é importante também a gente ter em mente. Então, como é que funciona essa pegada? Seguinte, o TDD, ele foi criado pelo Kent Beck, em 2002, através do livro Test Driven Development by Example, tá? Por que que esse cara criou? Eu recomendo que você leia esse livro, eu recomendo que você pesquise pelo Kent Beck. É uma referência, você tem que seguir, você tem que saber mais sobre esse cara. Mas o ponto aqui era muito claro, a motivação. E não é nenhuma motivação tão difícil de você entender. Desafio diário para a criação de um software com bugs difíceis de detectar. Então, esse é um ponto. Com complexidade crescente.

**[03:24]** Olha só que interessante ao longo do tempo o software só aumenta a complexidade quanto mais complexo mais tende a ter bug e quanto mais código, mais difícil é entender aonde esse bug está tá, e lembre-se que a cultura de teste de software que nós temos hoje, com testes automatizados com coisas que a gente acabou de falar não era dessa forma naquela época, inclusive tá? Então tava muito claro que criar testes tá? Independente da metodologia hoje em dia é algo natural naquela época não era da forma como a gente trabalha hoje, tá? E o outro ponto aqui é entendimento dos requisitos de negócio.

**[04:11]** Então assim, galera, são dores claras que vinham muito naquela década de 2000 pra trás. Por quê? O software crescia, tinha problema, tinha problema, era difícil de entender aonde que era o problema. Eu mexia nesse problema, quebrava outro pedaço do software. E quando o software ia pro ar, o cliente falava que não era aquilo que ele queria. E ele não sabia o que ele queria, ou ele sabia, houve problema de comunicação muito claro. Então, como que eu consigo resolver esses tipos de problema? Como que eu consigo diminuir o bug? Como que eu identifico bugs mais rapidamente? Como que eu consigo, pelo menos, melhorar ou minimizar a complexidade ao longo do tempo do software? E como que eu evito o problema de comunicação para que eu crie um software que realmente atenda o que o cliente pediu.

**[05:07]** Então, essa que é a grande sacada do TDD. Basicamente, eu traria aqui para você essas três motivações. Obviamente, existem muito mais. Você já deve imaginar muito outras motivações sobre criação de testes. Mas o interessante é como que eu crio o processo de desenvolvimento que garanta essas três coisas. Porque uma coisa é criar testes. Eu posso criar meu software inteiro hoje e amanhã começar a criar os testes. Eu posso criar meu software inteiro hoje e amanhã começar a criar os testes. Mas se eu criar o teste depois que eu já criei o software, provavelmente a complexidade já cresceu.

**[05:58]** Provavelmente os bugs já estavam lá. E provavelmente os problemas de requisito de negócio já foram implementados de forma errônea. Então esse aí é o ponto. O TDD não é sobre testes. O TDD é sobre metodologia de desenvolvimento. Vamos lá. Como é que funciona o processo de trabalho do TDD? Bacana? A gente vai se aprofundar nisso, tá? A gente vai pegar um vídeo mais aprofundado só nesses três pontos, mas eu quero te adiantar aqui só pra te dar uma palhinha aqui pra gente trabalhar. É o seguinte, o TDD ele parte do princípio do seguinte.

**[06:47]** Eu vou criar um teste de algo que não existe, tá? E se eu crio algo que não existe, esse teste vai falhar. Aí o que eu vou fazer? Eu vou criar algo, tá? E esse algo vai passar. Por quê? Porque se eu estou criando o teste com aquelas condições, eu vou criar um código baseado naquelas condições que façam com que o meu teste passe. que façam com que o meu teste passe. Mas, às vezes, a forma de como eu fiz esse software passar, as condições que eu criei esse software, foram uma gambiarra só, mas estava passando. O importante é o teste passar.

**[07:38]** Uma vez que eu fiz o teste passar, eu vou pegar toda aquela gambiarra que eu fiz e vou fazer com que o meu código fique decente. Então, eu vou refatorar. Essa é a ideia básica do TDD. Se você nunca ouviu falar ou estava começando a entender a ideia do TDD, ou mesmo se você sempre torceu o nariz e está olhando esse fluxo e não gostando e eu digo pra você por quê porque a primeira vez que eu olhei eu torci meu nariz a segunda eu torci diversas vezes eu fiz isso mas hoje eu tenho uma opinião bem formada inclusive de quando usar quando não usar quando que isso funciona e a gente vai seguir isso inclusive eu vou ser uma pessoa extremamente franca aqui com vocês, inclusive, sobre TDD, tá?

**[08:27]** Mas a ideia principal é, você escreve um teste que falha, você faz o teste passar com o código atendendo os requisitos daquele teste e você refatora esse código para o código ficar decente, para que o código cresça com uma complexidade menor. Então, vamos seguir esses processos de trabalho, dinâmica, leis, regras e tudo mais

---

← [Pirâmide de testes e sistemas legados](../m02-introducao/f410-m02-a05-piramide-de-testes-e-sistemas-legados.md) · [Principais dificuldades do TDD](../m02-introducao/f410-m02-a07-principais-dificuldades-do-tdd.md) →
