---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Introdução"
aula: 3
titulo: "Problemas que testes resolvem"
duracao: "04:32"
status: transcrita
conteudo_id: 14876
video_id: "5bd046c8-2855-45d1-8bf4-43e4c9222b98"
temas: []
---

# Problemas que testes resolvem

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Introdução](f410-m02-introducao.md)

← [Testes automatizados e motivações](../m02-introducao/f410-m02-a02-testes-automatizados-e-motivacoes.md) · [Tipos de testes](../m02-introducao/f410-m02-a04-tipos-de-testes.md) →

## Transcrição

**[00:00]** Bom, pessoal, ainda falando sobre testes automatizados e não necessariamente test-driven development, a gente vai falar sobre alguns problemas que a gente resolve com isso. Bom, regressão. Cada nova alteração no código, existe o risco de introduzir bugs que afetam funcionalidades que antes funcionavam corretamente. Os testes detectam essas regressões. Foi o que a gente acabou de falar no slide anterior mudei, não tenho mais medo de refatorar código por quê? porque os testes me garantem e o mais interessante é não é só refatorar é melhorar, alterar criar novas regras de negócio então lembrando, o software ele não é algo que foi feito para ficar estático, ele muda o tempo todo.

**[00:49]** E, obviamente, se o comportamento do software muda, o que acontece? Coisas, obviamente, que eram antigas e foram alteradas, têm que ser readaptadas, mas, às vezes, são novas funcionalidades ou recursos que você está adicionando, mas que podem impactar em recursos que já estavam funcionando. E os testes garantem isso aqui para a gente. Outra coisa interessante aqui é a parte de cobertura inadequada dos testes. Por quê? Sem os testes automatizados, é difícil a gente garantir que todas as partes do nosso código foram testadas. Você vai ver que, independente da linguagem de programação, normalmente você tem algo que a gente chama de Code Coverage, que basicamente gera um relatório para a gente e mostra todos os pedaços do software que o teste não está cobrindo.

**[01:42]** Às vezes a gente faz um if e testou, mas o else daquela parada não foi testada. Ou seja, a gente consegue ver quais são as condições que a gente não conseguiu testar. E isso traz pra gente, dá uma clareza muito grande pra gente. Uma outra coisa também aqui é a parte de dependência de conhecimento humano. As equipes, elas dependem apenas de testes manuais. Elas podem enfrentar problemas quando membros-chave saem ou se ausentam, porque o conhecimento não pode estar documentado, padronizado. O que acontece? Às vezes você tem algumas pessoas na equipe que testam o software, tá? E, obviamente, principalmente a galera de IKEA, né, eles têm, vamos dizer, uma checklist, eles têm passos a passos como eles acabam testando. Mas o que acontece é o seguinte, novamente, existe a parte de repetibilidade, existem pessoas que estão um pouco mais cientes daquela parte do sistema que é mais crítico e tudo mais.

**[02:42]** Então, tudo que necessita de um humano pra fazer o feijão com arroz, a gente tem menos performance e mais chance de a gente não testar direito. O teste automatizado, ele resolve esse problema. Porque independente do desenvolvedor que vai trabalhar, eu troco o desenvolvedor, os testes vão ser realizados da mesma forma. Agora um ponto que eu quero trazer aqui para vocês é, eu não estou dizendo que os testes automatizados eles vão resolver 100% dos problemas, tá? O grande ponto é, nós ainda necessitamos, tá? De pessoas, de humanos testando, fazendo o que tem que fazer, e nesse tipo de ponto não é apenas código, é testar interface, usabilidade, então existem diversos outros formatos.

**[03:30]** Mas o ponto é que nós, como desenvolvedores, a gente consegue evitar um trilhão de problemas antes que essas pessoas acabem fazendo os testes. E o grande ponto é, imagina que você desenvolve todo o seu código, manda para uma área pra testar. Obviamente vai ter um monte de bug, tá? Obviamente já vai ter um monte de bug. Agora, se você puder evitar 80% desses bugs, só com seus testes automatizados, acredite, o processo vai fluir mais rápido, porque já pensou toda vez, manda pro cara de Ikea, e toda vez aquele cara de Ikea vai falar, tá tendo de novo aquele problema. Então, demora muito, o feedback, né, o feedback loop que a gente tem ali, ele acaba sendo muito lento. Então, teste automatizado dá o resultado na sua cara, na hora, tá?

**[04:19]** E aí, então, né, no próximo slide, a gente vai começar a falar sobre os principais tipos de testes. Vamos falar sobre isso e a gente volta em seguida. Vamos nessa.

---

← [Testes automatizados e motivações](../m02-introducao/f410-m02-a02-testes-automatizados-e-motivacoes.md) · [Tipos de testes](../m02-introducao/f410-m02-a04-tipos-de-testes.md) →
