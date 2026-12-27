---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Testes automatizados vs IA"
aula: 8
titulo: "Caminho feliz vs caminho teste e Edge Cases"
duracao: "03:45"
status: transcrita
conteudo_id: 17594
video_id: "64f99282-0ac6-4074-a331-b04ea651c3bc"
temas: []
---

# Caminho feliz vs caminho teste e Edge Cases

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Testes automatizados vs IA](fc08-m06-testes-automatizados-vs-ia.md)

← [Report dos testes que poderiam ser removidos](../m06-testes-automatizados-vs-ia/fc08-m06-a07-report-dos-testes-que-poderiam-ser-removidos.md) · [Gerando report the Edge Cases](../m06-testes-automatizados-vs-ia/fc08-m06-a09-gerando-report-the-edge-cases.md) →

## Resumo da plataforma

### Happy Path como tendência natural da IA
A IA tende a gerar primeiro os testes do Happy Path porque esse é o fluxo mais explícito, mais linear e mais fácil de inferir a partir do código. Isso produz uma suíte que parece organizada e produtiva, mas cobre principalmente o comportamento esperado quando tudo dá certo. Retomando a discussão sobre cobertura ilusória, o problema não é a existência desse tipo de teste, e sim tratá-lo como proteção suficiente. Uma auditoria madura precisa perguntar quais comportamentos críticos continuam sem teste quando o fluxo sai do normal.

### Sad Path como contraponto necessário
Sad Path é o conjunto de cenários em que o sistema falha, rejeita entradas, interrompe o fluxo ou precisa reagir a condições inesperadas. Esses testes existem para verificar se o software continua previsível mesmo quando a execução não segue o caminho feliz. Em vez de confirmar apenas que a regra funciona em condições ideais, eles validam o que acontece quando algo quebra, falta ou chega em formato inadequado. É nesse ponto que a robustez real da aplicação aparece.

### Edge Cases como foco prioritário de auditoria
Edge cases são casos de borda que empurram o sistema para condições menos comuns, mas plausíveis, onde defeitos importantes costumam surgir. Eles merecem prioridade porque muitos bugs graves não aparecem no fluxo principal, e sim em combinações raras, estados incompletos ou entradas fora do padrão esperado. Quando a IA recebe instruções genéricas, ela tende a ignorar essas bordas e a repetir cenários óbvios. Por isso, a auditoria não deve apenas remover excesso: ela também precisa localizar ausências críticas exatamente nesses pontos.

### Error handling como comportamento testável
Error handling não é detalhe técnico secundário; é comportamento do sistema e precisa ser testado como tal. Sempre que uma exceção, falha de dependência ou violação de regra puder ocorrer, o teste deve verificar qual resposta o sistema produz, como preserva consistência e se comunica o problema corretamente. Isso inclui validar se a aplicação falha de forma controlada, em vez de simplesmente explodir ou mascarar o erro. Um sistema só está realmente protegido quando o tratamento de erro também foi especificado em testes.

### Testes importantes ausentes
Uma suíte pode ter muitos testes e ainda assim estar sem os testes mais importantes. Isso acontece quando há validações triviais em excesso, enquanto cenários que quebram fluxo, geram efeito colateral ou expõem fragilidade operacional continuam sem cobertura. O exemplo clássico é gastar esforço confirmando detalhes simples, como formato básico de e-mail, e deixar sem teste o comportamento diante de falhas relevantes da regra de negócio. A ausência crítica não aparece no volume da suíte; ela aparece no tipo de risco que ficou sem verificação.

### Planejamento para descobrir lacunas
Depois de auditar o que pode ser removido, o próximo passo é planejar a busca por testes que deveriam existir e não existem. Esse planejamento pode ser feito pedindo à IA uma análise específica de edge cases não implementados, em vez de apenas solicitar “mais testes”. A diferença é estratégica: a instrução deixa de premiar quantidade e passa a orientar a descoberta de vulnerabilidades. Quando o prompt explicita bordas, exceções e caminhos tristes, a IA tem mais chance de produzir testes com valor real.

### O exemplo da falsa segurança operacional
Dizer que a suíte tem 80% de cobertura pode soar convincente, mas esse número não garante proteção contra falhas relevantes; esse ponto já foi estabelecido anteriormente. O risco concreto aparece quando a maior parte dessa cobertura vem de cenários fáceis, enquanto os comportamentos que realmente quebram o sistema continuam sem teste. Nessa situação, a equipe acredita estar segura, mas a primeira exceção fora do fluxo comum revela a fragilidade da suíte. Cobertura alta sem sad path testado continua sendo uma forma de confiança enganosa.

## Transcrição

**[00:01]** Bom, pessoal, voltando aqui. Então, o primeiro ponto que eu trouxe aqui para vocês foi referente a planejamento em relação a testes que, em tese, não deveriam estar sendo criados. Ou seja, são testes inúteis que poderiam não existir na sua aplicação. Por outro lado, existe uma outra forma também, que é em relação à implementação, que é o seguinte, faça um planejamento, ou seja, modo plan, solicitando uma análise de testes de edge cases que ela não implementou. E muitas vezes pode tender a fazer testes óbvios, porém, pode evitar realmente pegar as situações importantes que não seguem o fluxo comum da aplicação. O que isso significa, galera? Uma das coisas que a IA mais faz é algo que a gente chama de Happy Way ou Happy Path, ou seja, basicamente é o caminho feliz. Ela vai testar tudo aquilo que, na realidade, é testável, mas não pega as exceções. E a gente sabe, galera, que grande parte dos problemas graves que acontecem no nosso software, no final das contas, são exatamente aquelas pegadinhas que a gente não preveu, tá? E pegadinhas desse tipo de coisa, normalmente, a gente chama de edge cases, ou seja, são casos de borda, são casos que e fazem a gente cair num caminho onde o nosso software em si não está olhando, e que provavelmente pode dar ruim. Por exemplo, a Error Handler. Certo? Basicamente, como que eu vou lidar com erros, com exceções, com situações que a gente não esperava que o sistema poderia produzir, e se ele produzir, o que vai ser feito?

**[02:03]** O que acontece se acontecer esse tipo de situação nessa regra de negócio? Ou seja, são testes de edge cases, tá? Ou seja, são testes que trazem o caminho triste. Ou seja, não aquele happy way, ele traz o caminho triste. Ele vai tentar testar e vai fazer testes daquilo que realmente faz as coisas darem errado. E isso aí é importante porque a gente não fica mais naquela falsa sensação que o nosso software está bem testado. Quando eu chego para o meu chefe e falo que eu tenho 80% de cobertura do meu software, ele vai falar que eu sou o cara e que IA é o que é para gerar testes. Mas, às vezes, eu tenho um monte de testes validando se o e-mail tem um arroba, tá? E os testes que realmente importavam, que quebram o fluxo, que podem gerar ali um baita efeito colateral, eles não foram criados, eles não foram pensados. E por isso que eu pego muito no pé, realmente, de fazer questão de ter um capítulo sobre testes, galera. Porque teste é uma das coisas que mais nós, desenvolvedores, a gente gosta de utilizar IA para fazer. Eu vejo muitos desenvolvedores criando tanta coisa ruim com teste, galera, simplesmente por falta de instrução, por falta de assistir uma aula como essa. Eu não sei como é que você hoje, nesse momento, cria e organiza os seus testes, mas eu espero que isso realmente possa te ajudar, tá? No próximo vídeo, então, o que a gente vai fazer? A gente vai fazer o oposto do que a gente fez em Modo Plan. A gente vai pedir pra ele trazer testes que não estavam se não foram criados e que deveriam existir por ser casos de borda, beleza? Então, vamos nessa!

---

← [Report dos testes que poderiam ser removidos](../m06-testes-automatizados-vs-ia/fc08-m06-a07-report-dos-testes-que-poderiam-ser-removidos.md) · [Gerando report the Edge Cases](../m06-testes-automatizados-vs-ia/fc08-m06-a09-gerando-report-the-edge-cases.md) →
