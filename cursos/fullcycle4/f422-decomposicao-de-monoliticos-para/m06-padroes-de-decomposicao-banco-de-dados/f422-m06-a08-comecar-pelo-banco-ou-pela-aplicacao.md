---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Decomposição de monolíticos para microsserviços"
modulo: "Padrões de Decomposição - Banco de dados"
aula: 8
titulo: "Começar pelo banco ou pela aplicação"
duracao: "06:01"
status: transcrita
conteudo_id: 17295
video_id: "7fddaa33-90dc-48b0-8739-d7445de9d393"
temas: []
---

# Começar pelo banco ou pela aplicação

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Decomposição de monolíticos para microsserviços](../f422-decomposicao-de-monoliticos-para.md) › [Padrões de Decomposição - Banco de dados](f422-m06-padroes-de-decomposicao-banco-de-dados.md)

← [Tracer Write](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a07-tracer-write.md) · [Relacionamentos e chaves estrangeiras](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a09-relacionamentos-e-chaves-estrangeiras.md) →

## Transcrição

**[00:00]** Bom, pessoal, nas aulas anteriores, eu mencionei para vocês que os padrões que nós estamos vendo, eles são válidos tanto para o caso de você começar a decomposição pelo banco de dados ou pelo código. Apesar de nós termos começado a falar dos padrões de decomposição na parte da aplicação, isso não significa que você deva começar pela aplicação, tá? As duas opções, elas são válidas. Elas são válidas e vai depender do seu contexto, do seu cenário. Quando nós dividimos o banco de dados primeiro, nós temos a facilidade de reverter e ajustar as alterações. Afinal de contas, nós temos uma única aplicação. Então, qualquer alteração que nós precisamos fazer será naquele mesmo código fonte. Nós não precisamos orquestrar, nós não precisamos coordenar nenhuma release, nenhum deploy, nada do tipo. É bem tranquilo nós fazermos os ajustes à medida que nós vamos decompondo, que nós vamos criando novos esquemas, novos bancos de dados, alterando até mesmo esquema caso necessário, e tudo isso sem grande impacto aos consumidores do nosso serviço. Então, é uma opção realmente bem interessante trabalhar com a divisão do banco de dados primeiro.

**[01:10]** É claro que nós vamos ter alguns problemas. Primeiro que nós vamos aumentar o número de chamadas ao banco de dados ou aos bancos de dados, uma vez que agora nós precisamos fazer os join quando necessário em memória. Então, muitas vezes nós vamos precisar consultar uma informação em um banco de dados, em um schema. e nós vamos precisar juntar essa informação com uma tabela que está em um outro banco de dados ou em um outro esquema tudo isso vai acontecer em memória então você já não consegue mais fazer aquele join e também você vai acabar quebrando a integridade referencial agora nós temos informações sendo referenciadas em diferentes esquimas e, claro, também transacional, como nós já, inclusive, comentamos aí em aulas anteriores. Acontece que esses problemas aqui vão acontecer também quando nós estivermos dividindo a aplicação em si, trabalhando ali no nosso código-fonte. Então, são problemas que precisam ser tratados, que precisam ser endereçados.

**[02:07]** Então acaba que eu acho que esse porém aqui, ele é um preço que a gente vai pagar, que nós precisamos pagar de todas as formas. Então eu acho que é um preço que vale a pena ser pago. Começar a dividir, melhor dizendo, o banco de dados, primeiro, é uma estratégia interessante. E às vezes, em muitos casos, essa questão de múltiplas chamadas, a banco de dados diferentes, não vai ser um problema, não vai atrapalhar tanto a latência, vai ter uma latência maior, Porém, essa latência adicional não representa um problema para a sua aplicação e também, às vezes, a integridade referencial. Ela já está sendo tratada no código como deveria ser. Em muitos casos, você não vai ter esse problema de transações. Às vezes, você divide o banco de dados de forma que as suas transações ainda vão acontecer num banco de dados único, você não tem transações que precisam.

**[03:01]** que precisam acontecer em vários bancos de dados, onde nós teremos que aplicar um padrão de saga ou alguma outra coisa do tipo. Então, tem cenários em que esse porém aqui é bem tranquilo de ser contornado ou de ser aceito, ele é admissível. Agora, o principal problema é que, quando nós dividimos o banco de dados, nós não temos os benefícios esperados da decomposição de um monolito. Então, você pode dividir o banco de dados, trabalhar. É um trabalho, geralmente, que vai demorar, que vai demandar esforço da sua equipe. Porém, quando ele finalizar, não vai mudar nada. O modelo de trabalho de vocês, as dificuldades que vocês tinham antes, vão...

**[03:47]** Continuar. Você não vai ter aí nenhum benefício simplesmente dividindo o banco de dados. Isso pode ser um problema, tá? Às vezes a sua equipe, aquela aplicação, ela precisa o mais rápido possível ser decomposta, né? Porque o problema de delivery ou de delivery contention, né, que nós mencionamos ali no começo do curso, ele já é um problema muito grande que está atrapalhando bastante e somente dividindo o banco de dados você não vai resolver esse problema. Então, vai depender daquilo que você precisa resolver com mais urgência. A divisão do banco de dados, em primeiro lugar, vai te dar mais tranquilidade quando você estiver trabalhando com o código e até mesmo durante a decomposição do banco de dados, porque qualquer coisa que acontecer, qualquer problema, é tranquilo de você reverter, já que você está trabalhando com uma única aplicação.

**[04:34]** porém tem o problema de demorar a visualizar benefício. Os benefícios, o valor que isso entrega, é geralmente bem baixo a curto prazo. Agora, se a sua aplicação, se a sua equipe, ela consegue esperar, ela consegue enxergar os benefícios a médio e longo prazo, isso é admissível? Então, é uma boa estratégia. Você pode também trabalhar em um modelo um pouco mesclado. Vamos dizer assim, primeiro você trabalha decompondo a aplicação no código, porém naquele esquema de monolito modular que nós falamos. Então você não vai ter ainda microserviços, porém você está decompondo em módulos, o que já traz os benefícios que nós esperamos quando nós vamos decompor. Pelo menos muitos dos benefícios já vão ser perceptíveis.

**[05:23]** Logo depois, após você fazer essa decomposição em módulos, você trabalha na decomposição do banco de dados, porque ainda você tem um único código fonte, então vai ser tranquilo ainda essa questão de reverter e ajustar as alterações. E depois, somente depois de ter modularizado e de ter dividido o banco de dados, é que você faz a segregação de fato daqueles módulos para novas aplicações. Agora cada um dos módulos se transformará em um novo microserviço. Então, observe que tem várias opções, mas é importante considerar os benefícios e as desvantagens de cada uma dessas opções.

---

← [Tracer Write](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a07-tracer-write.md) · [Relacionamentos e chaves estrangeiras](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a09-relacionamentos-e-chaves-estrangeiras.md) →
