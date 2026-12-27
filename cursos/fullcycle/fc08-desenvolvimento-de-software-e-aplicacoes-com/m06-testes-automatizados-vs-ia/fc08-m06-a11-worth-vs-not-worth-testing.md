---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Testes automatizados vs IA"
aula: 11
titulo: "Worth vs NOT worth testing"
duracao: "08:10"
status: transcrita
conteudo_id: 17597
video_id: "1089a25d-7b24-421e-ba5b-e99be5e4edfa"
temas: []
---

# Worth vs NOT worth testing

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Testes automatizados vs IA](fc08-m06-testes-automatizados-vs-ia.md)

← [Skill para Test Guidelines](../m06-testes-automatizados-vs-ia/fc08-m06-a10-skill-para-test-guidelines.md) · [Explorando Modos de Criação e de Auditoria](../m06-testes-automatizados-vs-ia/fc08-m06-a12-explorando-modos-de-criacao-e-de-auditoria.md) →

## Resumo da plataforma

### Worth vs. Not Worth Testing
Um teste vale a pena quando reduz incerteza relevante sobre comportamento, integração ou fluxo crítico; ele não vale a pena quando apenas repete cobertura já obtida em outra camada ou verifica algo trivial. A decisão não depende só do tipo de teste, mas do valor incremental que ele adiciona. Se um caso já está suficientemente coberto por uma camada mais adequada, adicionar outro teste para o mesmo risco tende a gerar redundância, custo de manutenção e falsa sensação de segurança.

### Mock Health
Mock health é um critério de qualidade para detectar quando um teste supostamente unitário está artificial demais para continuar sendo útil. A regra prática de no máximo três mocks por teste funciona como um alerta operacional: acima disso, o teste provavelmente está modelando dependências demais e comportamento de menos. Quando um teste exige quatro ou cinco mocks, vários arquivos fake e muita preparação para validar algo pequeno, o desenho sugere reclassificação para integração ou remoção do teste.

### Over-mocking no front-end
Front-end é especialmente propenso a over-mocking porque componentes frequentemente dependem de router, context, API e hooks ao mesmo tempo. Quando tudo isso é mockado, o teste deixa de validar comportamento real e passa a confirmar que os próprios mocks foram configurados de forma coerente entre si. Um componente simples, como um botão, não deveria exigir uma infraestrutura artificial extensa apenas para provar um resultado esperado em um cenário fabricado.

### Cada camada tem um propósito
A pirâmide de testes só faz sentido quando cada camada responde a um tipo diferente de risco. Unit Test existe para provar que lógica isolada funciona; Integration Test verifica se partes distintas realmente se conectam; E2E confirma que a cadeia completa opera como sistema. Quando uma camada tenta substituir todas as outras, surgem testes lentos, frágeis ou redundantes.

### Unit Test
Unit Test valida lógica isolada, como branching, calculations e domain rules. Ele é rápido, localiza com precisão o ponto quebrado e deve ser a primeira linha de defesa para funções e condicionais com comportamento relevante. Sem essa camada, uma falha em integração informa que algo deu errado, mas não mostra com clareza se o defeito está em uma regra pequena de domínio ou na composição maior.

### Integration Test
Integration Test prova que partes que funcionam separadamente também funcionam juntas, como API com banco de dados, services com repositories e componentes com context. O objetivo é capturar mismatches entre contratos, dados e expectativas que os testes unitários não enxergam. Um conjunto de units pode passar integralmente e, ainda assim, falhar quando os componentes são conectados no fluxo real.

### End-to-End
E2E valida o fluxo completo atravessando todos os layers relevantes, como request, middleware, service, banco de dados e response, ou um fluxo de navegador que dispara chamadas de backend e até external services. Esse tipo de teste não existe para detalhar cada regra interna, mas para confirmar que a cadeia inteira funciona em conjunto. Em back-end, isso pode aparecer como uma chamada real ao endpoint via curl; em front-end, como um fluxo browser-driven.

### Redundância entre camadas
Retomando a ideia de propósito por camada, um teste deixa de valer a pena quando repete exatamente o risco já coberto por outra camada mais barata ou mais precisa. Se um Integration Test já cobre adequadamente um caminho completo da API, criar vários scripts E2E externos para o mesmo comportamento pode ser desperdício. E2E deve ficar concentrado nos fluxos críticos do usuário e na validação do sistema como todo, não na repetição massiva do que integração já garante.

### O que priorizar e o que pular
Funções com condicionais, cálculos, regras de domínio e state machines tendem a merecer Unit Tests porque concentram lógica com risco real de erro. Getters, trivial utils, config e schema validation podem ser pulados quando não agregam sinal suficiente ou quando já estão protegidos por outras garantias. Em integração, endpoints, auth, permissions, errors, banco de dados, services e componentes com context costumam ser alvos valiosos; simple CRUD já coberto por E2E ou static rendering pode não justificar testes adicionais.

### Distribuição prática da suíte
A menor quantidade de testes da suíte deve estar em E2E, porque essa camada é a mais cara e a mais sujeita a lentidão e manutenção. A base tende a ficar em Unit Tests, com Integration Tests cobrindo os pontos de acoplamento entre partes relevantes do sistema. Essa distribuição evita cobertura ilusória: nem tudo vira E2E, nem tudo é forçado a caber como unit com excesso de mocks.

## Transcrição

**[00:00]** Bom, pessoal, o seguinte, o que não vale testar? E aqui a gente tem uma outra parada também, que é mock health. O que isso significa, galera? Basicamente, eu não sei qual é o seu nível, acredito que você já deva trabalhar com testes, trabalhem com mocks, ou seja, às vezes você quer testar uma unidade de algo sem depender de um componente externo, porque se aquele componente externo tiver erro, o seu teste pode o seu componente pode ter erro que não é dele, porque ele tem uma dependência externa. Então, para isso, a gente cria mocks, que é uma forma de a gente... Depender de algo que a gente garante que vai funcionar porque não é um componente externo, é um componente fake. Agora, eu coloquei aqui algo bem explícito. No máximo, três mocs por teste. Isso significa que se você está usando, se você está tendo mais do que isso, isso não é um comportamento. Se um teste precisa de mais de quatro mocs, você tem que reescrever isso como um teste de integração ou remover isso, tá? Imagina que para eu testar um unit test eu tenho que criar cinco mocs. Cara, imagina eu ter que criar cinco mocs, sei lá, mais cinco arquivos, um monte de classe para eu testar um comportamento bobo. Cara, se o negócio depende de tanta coisa, provavelmente esse cara não deveria ser um unit test, ele deveria provavelmente ser um integration test.

**[01:32]** Então, se você precisa de muito mock para testar, esse teste está gritando para ser um teste de integração, provavelmente. E aqui eu coloquei, front-end tests are especially prone to over-mocking. Component tests with mocked router, mocked context, mocked API, mocked hooks, testings, nothing real. porque eu estou testando mocks, no final das contas, que naquele momento não vão servir nada para o front-end quando eu estou testando um componente, enchendo esse cara de mocks. No final das contas, às vezes o meu componente é um botão e eu enfiei um monte de coisa, um contexto, um router, para garantir que aquele botão, naquela parada ali, ele retornou o que eu estava imaginando, tá? Outra coisa que eu fiz aqui foi selecionar layers, tá? Ou seja, each layer has a purpose, ou seja, cada layer tem um propósito. Então, aqui eu defini, galera, aquela parada que eu falei aqui pra vocês, tá? E que essa definição é muito forte porque ela vai, na real, botar a regra do jogo, do que é Unit Test, o que é Integration e o que é E2E, e essa interpretação pode mudar de acordo com o que você acredita, o que a sua empresa acredita, o que o seu time acredita, o que o seu projeto naquele momento está acreditando e não necessariamente você acredita, tá? Então, aqui é o seguinte, Each Layer Has a Purpose, ou seja, Unit Test, ele prova a...

**[03:07]** que a lógica isolada funciona. Branching, calculations, domain rules, eles são rápidos, eles pegam pontos específicos do que quebrou e eles devem ser a primeira coisa que você deve escrever para qualquer função ou condicionais. E, sem eles, quando um integration test falha, você não sabe aonde o problema está. Isso é um ponto importante, galera. Às vezes a gente tem um teste de integração que deu pau e você sabe que o teste falhou, mas a gente não sabe que o teste falhou porque deu um erro num if de uma classe pequenininha que tinha uma lógica de domínio. Sendo que, se esse if tivesse errado e tivesse um unit test, essa parada iria passar. Integration Tests. Ele prova pedaços de WorkTogether. Basicamente, API mais banco de dados, services mais repositórios, componentes mais contexto. Eles tentam pegar os mismatches, o que não match.

**[04:07]** me esmete, galera, o que não casa e tenta pegar bugs que os testes de unidade não conseguem ver. Às vezes, eu tenho um monte de testes de unidade que funcionam maravilha, mas quando eu grudo tudo para funcionar em paralelo, junto, alguma coisa quebra. Então, o teste de integração consegue ver que, apesar dos meus testes de unidade, alguma coisa vai quebrar. E aqui, testes end-to-end. Ele prova o fluxo completo end-to-end, ou seja, uma chamada completa de uma API passando por todos os layers de request, middleware, service, banco de dados, response, ou a browser-driven test that triggers backend calls or a flow que inclui external services. Aqui, they validate that the entire chain works together, not just individual pieces. Ou seja, ele pega o sistema como um todo. E perceba uma coisa importante para você se ligar. Eu separei aqui desde uma full API transversal all layers. Por que eu estou dizendo isso? Porque muitas vezes você está num projeto back-end. Projeto back-end tem test end-to-end.

**[05:17]** que, sei lá, você faz uma chamada, a curl, por exemplo, no endpoint, ele tem que passar por todos os layers do sistema, ou seja, mas também aqui acaba entrando em lados de front-end, por exemplo, somente para constar. E aqui, então, eu tenho uma tabelinha básica para a gente olhar, deixa eu botar aqui para visualizar, que vai ficar melhor para a gente conseguir ver. Então, aqui, a unit, funções com condicionais, calculations, domain rules, state machines, Skip, Getters, Trivial Utils, Config, Schema Validation. Integration, API Endpoints, Out Permissions, Errors, Banco de Dados, Serviços, Componentes e Contexto. fazer um skip de simple crude que já está coberto, sei lá, por um end-to-end ou um static rendering, por exemplo. Um end-to-end, critical user flows, autenticação, upload, core workflows, full API traversals aqui. Ou seja, flows que já estão bem cobertos por testes de integração. Às vezes, testes de integração já cobrem ali muita coisa de testes end-to-end. Às vezes, eu não preciso necessariamente fazer diversos scripts para bater na minha API por fora, sendo que eu tenho um teste de integração que consegue cobrir todo esse caminho. Então, muitas vezes, eu não preciso desses testes end-to-end, porque a gente quer evitar, galera, testes repetitivos. Se eu sei que aquele teste de integração, de forma geral, ele agrega o valor pra toda aquela operação, talvez o teste end-to-end, ele vai testar não somente esse fluxo, mas outros fluxos em conjunto pra garantir que tudo funcione. Mas o ponto importante que a gente tem que levar em consideração é, né?

**[07:10]** você não vai fazer tudo end-to-end, sendo que você tem um monte de integração. End-to-end é a menor quantidade de testes que você vai colocar no seu sistema. Então, essa aí faz mais uma parte aqui dessa skill que eu criei e eu queria passar ponto a ponto somente por questões de clarificação. Eu sei, galera, que é uma teoria, mas eu quero que você tenha claro os pontos que você tem que explorar e você vai ter esse arquivo, mas eu quero trazer, explicar e a gente ir discutindo isso aos poucos. No próximo vídeo, a gente vai falar sobre o writing test, porque aqui a gente está pensando muito em quais os critérios que a gente tem que ter. A gente está falando muito de critérios, de quando escrever, quando não escrever, o que é um teste que vale a pena e um teste que não vale a pena.

**[07:59]** Então essa aqui é a ideia e a gente está definindo os pontos. Agora a gente vai para o mode writing, a gente vai ter dois modos aqui nessa skill. Vamos nessa!

---

← [Skill para Test Guidelines](../m06-testes-automatizados-vs-ia/fc08-m06-a10-skill-para-test-guidelines.md) · [Explorando Modos de Criação e de Auditoria](../m06-testes-automatizados-vs-ia/fc08-m06-a12-explorando-modos-de-criacao-e-de-auditoria.md) →
