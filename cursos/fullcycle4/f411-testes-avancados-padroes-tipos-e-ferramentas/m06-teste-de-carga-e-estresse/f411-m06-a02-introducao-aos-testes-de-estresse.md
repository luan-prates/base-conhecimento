---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testes avançados: Padrões, tipos e ferramentas"
modulo: "Teste de carga e estresse"
aula: 2
titulo: "Introdução aos testes de estresse"
duracao: "04:29"
status: transcrita
conteudo_id: 16053
video_id: "7dfb04ff-b0e0-4e57-9639-9d989b7ed2de"
temas: []
---

# Introdução aos testes de estresse

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testes avançados: Padrões, tipos e ferramentas](../f411-testes-avancados-padroes-tipos-e-ferramentas.md) › [Teste de carga e estresse](f411-m06-teste-de-carga-e-estresse.md)

← [Introdução aos testes de carga](../m06-teste-de-carga-e-estresse/f411-m06-a01-introducao-aos-testes-de-carga.md) · [Apresentando o projeto](../m06-teste-de-carga-e-estresse/f411-m06-a03-apresentando-o-projeto.md) →

## Transcrição

**[00:00]** Agora nós iremos então falar sobre os testes de estresse e qual a diferença entre o teste de estresse e um teste de carga. Bom, quando nós falamos em teste de estresse, nós queremos identificar os limites do nosso sistema, o ponto de quebra. Algumas das perguntas que nós queremos responder são, até onde o meu sistema aguenta? Então, quantos usuários precisam acessar a minha aplicação simultaneamente para que então meu sistema comece a responder com mensagens de erro, para que então meu sistema comece a se degradar e eventualmente ele já não consiga mais responder a nenhuma requisição, ele fale completamente. Em qual momento os erros começam a surgir? de quantos usuários acessando a minha aplicação o meu sistema começa a retornar uma resposta de erro, porque as vezes o erro não vai acontecer de forma imediata e o colapso não vai ser total de forma imediata, as vezes a partir de um determinado ponto os erros vão começar a surgir, porém eles serão eventuais, porém vai chegar a um determinado ponto em que nenhuma requisição será mais respondida com sucesso, porque o sistema entrou em colapso total.

**[01:07]** Qual endpoint falha primeiro? Então isso aqui é interessante porque nos permite identificar aqueles gargalos, onde nós precisamos entrar em ação se necessário, para que a degradação do nosso sistema comece a acontecer um pouquinho mais tarde. O sistema consegue se recuperar sozinho? Ou então eu preciso de uma intervenção manual para que depois daquela sobrecarga o meu sistema volte ao normal, volte a atender as requisições. Existe algum circuit breaker que entre em ação? Bom, isso aqui é um ponto interessante, talvez você não saiba, nunca tenha ouvido falar sobre esse termo, mas um circuit breaker seria análogo a um disjuntor. Um disjuntor aí na sua casa, ele entra em ação quando há uma sobrecarga de energia elétrica. Então, para que seus equipamentos não se queimem, o disjuntor interrompe o fluxo de energia quando há uma sobrecarga nesse fluxo de energia.

**[02:00]** Um circuit breaker, aqui no contexto das nossas aplicações, seria mais ou menos igual. Quando há uma sobrecarga de requests, ele entra em ação e ele interrompe o fluxo de requests que a sua aplicação recebe e depois, quando o fluxo se normaliza, quando a sua aplicação se recupera, caso ela tenha colapsado, então o Circuit Breaker volta a permitir que as requisições sejam encaminhadas à sua aplicação. Às vezes é algo que faz sentido ser implementado em alguns contextos. A utilização de recursos aumenta de forma proporcional ao aumento da carga? Essa também é uma pergunta interessante que pode ser analisada através dos testes de estresse, porque às vezes há ali um vazamento de memória, as utilizações dos recursos não estão sendo feitas de forma correta e às vezes há um aumento desproporcional dessa utilização de recursos de acordo com o aumento de carga.

**[02:56]** Às vezes o aumento não é linear, então isso precisa ser identificado também. Algumas métricas que nós utilizamos, na verdade, são basicamente as mesmas que nós vimos ali para os testes de carga. Porque se nós pararmos para pensar de forma prática, um teste de carga é equivalente a um teste de estresse. Só que no teste de carga, nós estamos indo, ou melhor dizendo, no teste de estresse, nós estamos indo até o limite. Sem considerar somente os padrões de utilização do sistema. Nós vamos até o ponto onde o sistema já não aguenta mais. Mas as métricas que nós conseguimos colher são basicamente as mesmas. E com essas mesmas métricas nós conseguimos trabalhar nos testes de carga E também nos testes de estresse Então nós vamos aqui colher O tempo de resposta médio, isso através Do tempo, taxa de erro Drawput, utilização de memória CPU e de rede E o número de usuários simultâneos Então tudo isso, todas essas métricas Elas não serão Colhidas somente de forma estática Nós queremos identificar como elas se alteram também no decorrer do tempo, à medida que a nossa carga aumenta.

**[04:12]** E bom, quanto a teste de estresse é basicamente isso, porque é bem semelhante com o teste de carga, só que novamente nós estamos encontrando o ponto de quebra do nosso sistema. E agora nós partiremos para a parte prática do nosso módulo ou da nossa sessão.

---

← [Introdução aos testes de carga](../m06-teste-de-carga-e-estresse/f411-m06-a01-introducao-aos-testes-de-carga.md) · [Apresentando o projeto](../m06-teste-de-carga-e-estresse/f411-m06-a03-apresentando-o-projeto.md) →
