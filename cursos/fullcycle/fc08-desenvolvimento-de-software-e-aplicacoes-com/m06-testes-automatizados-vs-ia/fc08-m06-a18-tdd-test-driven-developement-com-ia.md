---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Testes automatizados vs IA"
aula: 18
titulo: "TDD - Test Driven Developement com IA"
duracao: "04:37"
status: transcrita
conteudo_id: 17604
video_id: "d73c44b5-3a6c-4ea2-911c-663f37ea9056"
temas: []
---

# TDD - Test Driven Developement com IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Testes automatizados vs IA](fc08-m06-testes-automatizados-vs-ia.md)

← [Testando navegação na prática com test case gerado](../m06-testes-automatizados-vs-ia/fc08-m06-a17-testando-navegacao-na-pratica-com-test-case-gerado.md) · [TDD na prática e analise de edge cases](../m06-testes-automatizados-vs-ia/fc08-m06-a19-tdd-na-pratica-e-analise-de-edge-cases.md) →

## Resumo da plataforma

### TDD como mecanismo de construção com IA
TDD é uma metodologia em que os testes deixam de ser uma verificação posterior e passam a dirigir a implementação. O ciclo começa pela escrita de um teste que falha, segue com a menor implementação capaz de fazê-lo passar e termina com a refatoração do código. Com IA, esse fluxo ganha força porque o teste funciona como uma restrição explícita: ele delimita o comportamento esperado e reduz a tendência do modelo de gerar código excessivo, genérico ou desalinhado.

### Test cases como fila de trabalho
Uma lista de test cases representa a sequência de comportamentos que a aplicação precisa adquirir. Em vez de implementar uma funcionalidade inteira de uma vez, escolhe-se um caso, escreve-se o teste correspondente, faz-se esse teste passar e só então se avança para o próximo. Essa granularidade importa porque cada teste concluído altera o contexto do sistema e influencia quais testes fazem sentido depois.

### Red, green e refactor
No estado red, o teste falha porque a implementação ainda não existe ou não atende ao comportamento esperado. No estado green, a meta não é produzir a melhor solução possível, mas a menor solução que satisfaça o teste atual. A etapa de refactor melhora estrutura, nomes, duplicações e organização sem alterar o comportamento já protegido pelos testes.

### Refatoração depois do teste passar
Refatorar após atingir green muda a ordem da decisão técnica: primeiro garante-se comportamento, depois melhora-se design. Isso evita otimizações prematuras e reduz o risco de reorganizar código sem uma rede de segurança. O teste aprovado permite reestruturar a implementação com mais confiança, porque qualquer regressão reaparece imediatamente.

### Vertical slices no TDD com IA
Vertical slices significam percorrer o ciclo completo para uma pequena fatia funcional: teste 1, implementação 1, refatoração 1; depois teste 2, implementação 2, refatoração 2. Esse formato contrasta com horizontal slices, em que se escrevem muitos testes primeiro e só depois muito código, ou o inverso. Com IA, a abordagem vertical é especialmente importante porque cada iteração curta recalibra o contexto do modelo e melhora a qualidade das próximas decisões.

### Horizontal slices como anti-pattern
Escrever todos os testes antes de qualquer implementação quebra o feedback incremental que sustenta o TDD. Implementar tudo depois também enfraquece a descoberta progressiva do design, porque os testes futuros deveriam nascer a partir do aprendizado obtido nos testes anteriores. Quando a IA recebe um lote grande demais de objetivos, ela tende a preencher lacunas com suposições, o que aumenta a chance de código incorreto ou arquitetura inflada.

### Skills externas como apoio ao processo
Uma skill de TDD encapsula filosofia, princípios centrais, critérios de bons testes, anti-patterns e um workflow operacional que orienta a interação com a IA. Ela funciona como um conjunto de instruções persistentes para lembrar o modelo de confirmar interfaces afetadas, esclarecer behaviors esperados, identificar oportunidades de teste e decidir o que realmente vale a pena testar. O valor não está em automatizar pensamento, mas em impor disciplina ao processo.

### Critérios de bons testes no contexto da IA
Retomando os critérios de bons testes já estabelecidos, o ponto novo aqui é seu papel como mecanismo de controle da geração de código. Um good test delimita comportamento observável, evita ambiguidade e cria uma condição objetiva de aceite para a IA. Um teste ruim, por outro lado, induz implementações frágeis, acopladas a detalhes internos ou largas demais para orientar uma iteração pequena.

### Workflow guiado por perguntas
Antes de gerar código, a IA precisa operar sobre restrições claras: qual interface deve mudar, quais behaviors são esperados, quais oportunidades de teste existem e o que não será testado agora. Esse workflow evita que o modelo tente resolver o sistema inteiro de uma vez e força decisões incrementais. O resultado é um processo mais previsível, em que cada passo produz evidência executável antes da próxima expansão.

### IA guiada por restrições de teste
Quando o teste já está escrito, a IA deixa de programar apenas por descrição textual e passa a responder a um contrato executável. Isso altera profundamente o comportamento do modelo, porque a geração precisa satisfazer condições concretas para funcionar. Em vez de pedir “implemente essa funcionalidade”, o processo passa a dizer “faça este teste passar sem violar os anteriores”, o que tende a produzir código mais enxuto e alinhado ao objetivo imediato.

## Transcrição

**[00:01]** Bom, pessoal, e agora pra gente ir pro nosso último tópico sobre testes de software com inteligência artificial. Existe uma metodologia, acredito que você já deva ter ouvido falar, que é o TDD, Test Driven Development, algo extremamente antigo, e ela sempre foi uma ótima metodologia para o desenvolvimento de software e, sem dúvidas, pode ser uma abordagem extremamente válida para o processo de desenvolvimento com o IA. O que o TDD visa? Ele visa criar, primeiramente, os testes para depois fazer a implementação e a refatoração. Então, eu peguei isso aqui do site, do post do site do Martin Fowler, porque eu gosto dessa abordagem que ele coloca aqui. Você tem uma lista de test cases, ou seja, eu tenho uma lista de coisas que eu quero fazer na minha aplicação. Então, eu faço esses test cases que eu preciso, aí eu escolho um, Depois que eu pego um eu escrevo o teste, eu faço o teste passar e depois eu refatoro e pego o próximo e assim vai. Basicamente a gente trabalha com red, blue, green, ou seja, você escreve um teste e o teste vai falhar porque não tem implementação. Aí você implementa ele de uma forma mínima para esse teste passar.

**[01:17]** E depois que esse teste passar, você pega esse teste que passou e refatora esse teste para que esse código fique melhor. Porque a primeira vez, a gente faz ele passar de qualquer jeito, vamos dizer assim. E depois disso, a gente pode fazer esse cara passar, mas de uma forma refatorada, uma vez que o teste já está feito. Então, essa que é a ideia principal do Test Driven Development. E uma das coisas super interessantes que eu quero trazer aqui, referentes a essa parte do Test Driven Development, é que sim, galera, temos skills para Test Driven Development que possam nos ajudar a trabalhar no dia-a-dia com o TDD. Eu fiz alguns testes com algumas, eu tinha criado uma minha, mas eu vi uma skill que eu quero trazer aqui para vocês. Esse cara traz muito conteúdo, inclusive, no Twitter. Eu vou colocar aqui TDD.

**[02:14]** é esse Pocock, tá? Esse cara criou uma skill chamada TDD, tá? Existem esse cara, cara, esse Everything Cloud Code aqui é muito bom também, todos os... normalmente os que esses caras trabalham, tá? Mas eu instalei essa skill aqui no meu computador. Basicamente, ele fala filosofia, core principles, o que é um good test, o que é um test ruim, Anti-patterns, horizontal slices, ou seja, não escreva teste primeiro e depois toda a implementação, ou seja, trate red como escreva todos os testes e green, escreva todo o código. Na realidade, é para fazer realmente trabalhar como TDD, basicamente isso que ele está fazendo. Ou seja, wrong, horizontal, ou seja, red, escreva todos esses caras aqui, green, implemente todos esses caras.

**[03:11]** Na realidade, ele quer de forma vertical. Red, green, teste 1, implementação 1. Red, green, teste 2, implementação 2. Ele não quer que você faça todos os testes e todas as implementações, porque as coisas têm que ser sequenciais, nesse caso, quando você trabalha no TDD, principalmente porque a geração e a escrita de cada teste vai gerando a possibilidade e a criação dos próximos testes do que vai ser feito. E aqui ele criou um workflow, confirma com o usuário qual a interface que ele precisa mudar, confirma com o usuário quais são os behaviors, identifica as oportunidades, identifica as interfaces, e você não pode testar tudo. Então, o que ele vai utilizar para testar? E aí ele criou os pontos principais. Então, ele traz os primeiros pontos aqui, incrementar o loop, e o refactor que ele vai trabalhar. Eu não quero ficar lendo aqui o tempo inteiro a skill desse cara, mas eu fiz alguns testes aqui e eu tenho um exemplo desses caras que a gente vai olhar aqui no código. É bem interessante porque a gente começa a ver o quanto que o teste quando já está escrito para IA, ela muda completamente a forma de como ela mesma vai programar, porque ela tem as restrições para fazer as coisas funcionarem baseadas nos testes dela.

---

← [Testando navegação na prática com test case gerado](../m06-testes-automatizados-vs-ia/fc08-m06-a17-testando-navegacao-na-pratica-com-test-case-gerado.md) · [TDD na prática e analise de edge cases](../m06-testes-automatizados-vs-ia/fc08-m06-a19-tdd-na-pratica-e-analise-de-edge-cases.md) →
