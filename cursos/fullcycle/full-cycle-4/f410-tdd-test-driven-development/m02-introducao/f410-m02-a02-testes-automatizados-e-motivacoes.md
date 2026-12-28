---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Introdução"
aula: 2
titulo: "Testes automatizados e motivações"
duracao: "07:03"
status: transcrita
conteudo_id: 14875
video_id: "ebce41c2-ba8b-43f8-a3a6-97f3445d302c"
temas: []
---

# Testes automatizados e motivações

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Introdução](f410-m02-introducao.md)

← [Agenda](../m02-introducao/f410-m02-a01-agenda.md) · [Problemas que testes resolvem](../m02-introducao/f410-m02-a03-problemas-que-testes-resolvem.md) →

## Transcrição

**[00:00]** Então vamos nessa pessoal, testes automatizados, vamos recapitular principalmente se esse é o seu primeiro contato quando a gente está falando em testes automatizados, importante você lembrar também que teste automatizado é diferente daquele teste quando a gente acessa uma aplicação e a gente fica verificando se as coisas estão funcionando, tá? Então vamos lá, os testes automatizados são procedimentos de verificação do software executados por ferramentas ou scripts que avaliam se o comportamento da aplicação está de acordo com o esperado. Então, eu acho que essa é a grande ideia básica, tá? Mas um ponto que eu quero trazer aqui para você e eu quero que você tome isso como reflexão, é que um teste automatizado, no final das contas, ele é um investimento.

**[00:52]** E o porquê que eu digo que ele é um investimento? Vamos fazer o seguinte, todas as vezes que eu vou fazer um software, eu vou criar uma função, vou criar uma classe, não interessa o que eu vou criar, eu preciso validar de alguma forma se aquilo está funcionando. Vamos imaginar que cada vez que eu vou fazer isso, eu vou fazer isso manualmente. Então eu vou lá, gasto, sei lá, meus 10 segundos para dar um refresh no meu browser. Estou dando um exemplo bem simples no meu browser. Ou se eu rodo um script da minha aplicação para ver se funcionou. Maravilha. Vamos imaginar que para eu criar esse teste automatizado, eu vou demorar 5 minutos, 10 minutos que seja. Vamos imaginar que para eu criar um teste eu demore 10 minutos. E você vai perceber que a gente não demora 10 minutos para criar um teste automatizado.

**[01:40]** O que acontece? Ao longo do desenvolvimento, o que vai acontecer? De tempos em tempos, o tempo todo, você vai ter que ficar verificando manualmente se a sua aplicação está funcionando. E o que acontece? Você vai começar a perceber que de 10 em 10 segundos, de 1 em 1 minuto que você está testando manualmente, esse tempo vai se esvaindo. Tendo que quando você roda os testes automatizados, isso aí é um comando que você roda e ele faz toda essa verificação. Agora, o ponto aí é o seguinte, a gente está falando de um teste de um pedaço do seu código. Agora, vamos imaginar se a gente tivesse que fazer isso para 100, para 200, para 300, 500 pedaços do seu software que você tem que testar.

**[02:30]** Então, os testes automatizados, eles verificam se o software que tá sendo executado, ele mantém o comportamento da aplicação. Ele permite com que a aplicação, ela consiga evoluir, e se alguma coisa que você mexeu lá na ponta quebrar o seu teste ele vai pegar então teste automatizado hoje em dia é que nem controle de versão, você tem que ter não tem como não utilizar nos dias de hoje, tá? Não tem como trazer confiabilidade quando a gente tá trabalhando de teste, tá? Então, quando a gente tá falando de teste, a gente está falando de motivação, que é exatamente isso que eu acabei de falar. A gente tem eficiência e economia de tempo. Os testes manuais, eles podem ser demorados e propensos a erros humanos.

**[03:18]** Automatizar esses testes acelera o processo e libera os desenvolvedores para se concentrarem em tarefas complexas. E, novamente, eu não quero aqui falar assim, ah, dá economia de tempo, mas é claro, no começo você vai ter que gastar tempo para fazer esse teste. Mas você vai perceber que ao longo do projeto, isso aí cada vez mais vai ficando... Esse investimento se paga muito rápido. A real é essa. Agora, tem um ponto aqui que é uma questão que a gente acaba falando em qualidade, tá? Porque quando você tem teste automatizado, você consegue repetir esse mesmo teste da mesma forma, do mesmo jeito. Quando a gente testa essa parada de forma manual, o que acontece? Não tem jeito. A gente testa cada vezada de forma manual, o que acontece? Não tem jeito.

**[04:05]** A gente testa cada vez de uma forma diferente, a gente pode esquecer etapa. Então, muda muito as possibilidades. Então, você conseguir manter esses testes de forma consistente e que eu consiga repetir exatamente esses casos de teste que você cria, isso aí é algo que garante muito mais confiabilidade no seu processo de desenvolvimento. E uma coisa interessante também é que você consegue detectar erros de forma precoce. Por que eu estou dizendo isso? Quando você está desenvolvendo um software, principalmente no início, as coisas mudam bastante. E às vezes, conforme a gente vai avançando no software, a gente tende àquela mania de fazer algo novo funcionar e quebrar aquilo que estava funcionando.

**[04:54]** Então, esses erros que podem explodir lá em produção, normalmente eles são pegos antes, quando a gente está rodando esses testes. E, obviamente, quando você trabalha com testes, você tem mais facilidade para manter o teste. Por que eu digo isso? O ponto é muito claro. Quem nunca passou por uma situação que desenvolveu um software, uma classe, uma função extremamente complexa, mas essa função ficou toda porcona, ela ficou muito, mas muito feia mas ela tá funcionando aí passam dois meses e você vê, poxa, eu preciso refatorar esse negócio pra eu conseguir fazer com que eu faça novas modificações na função pro código ficar mais legível e tudo mais, sabe o que que acontece?

**[05:42]** a gente não faz ou a gente tem medo de fazer e fazer com que aquele trambolho que a gente criou pare de funcionar. Com teste automatizado você não tem esse medo, porque você consegue testar o tempo todo para cada pequena mudança na refatoração que você vai fazer naquela função, na classe, não interessa onde, se aquilo que você fez quebrou os testes. Se quebrou o teste, significa que aquela refatoração não deu certo. E se ela não deu certo, você volta e vai ajustando até fazer com que os testes possam passar. Então, quando eu não trabalhava com testes, o que eu mais tinha medo na minha vida era refatorar. Refatorar é uma das coisas mais importantes que a gente tem no software, porque é o que mantém ele ao longo do tempo.

**[06:31]** Se você não refatora, o software ele fica impossível de dar manutenção. Agora, se você não refatora porque tem medo, é porque falta teste, tá? Então, eu acho que isso aí, assim, é um dos pontos bem importantes pra gente entender quando a gente fala aí sobre testes automatizados. Fechou? Seguinte, próximo vídeo, a gente vai falar um pouco sobre alguns problemas que os testes automatizados resolvem, e a gente vai seguindo daí pra frente. Vamos nessa.

---

← [Agenda](../m02-introducao/f410-m02-a01-agenda.md) · [Problemas que testes resolvem](../m02-introducao/f410-m02-a03-problemas-que-testes-resolvem.md) →
