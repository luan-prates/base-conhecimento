---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Hexagonal e Clean Architecture"
modulo: "Problemas Arquiteturais no Projeto"
aula: 4
titulo: "Fat controllers e violação de camadas"
duracao: "07:27"
status: transcrita
conteudo_id: 17334
video_id: "6c4ddba9-de17-4cb9-973a-30018fec673b"
temas: []
---

# Fat controllers e violação de camadas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Hexagonal e Clean Architecture](../f417-arquitetura-hexagonal-e-clean-architecture.md) › [Problemas Arquiteturais no Projeto](f417-m02-problemas-arquiteturais-no-projeto.md)

← [Acoplamento ao framework](../m02-problemas-arquiteturais-no-projeto/f417-m02-a03-acoplamento-ao-framework.md) · [Duplicação de código](../m02-problemas-arquiteturais-no-projeto/f417-m02-a05-duplicacao-de-codigo.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre os Fetch Controllers e violação de camadas. São problemas muito comuns nos projetos. Que são esses controllers enormes que nós criamos com múltiplas linhas. E nós temos um dos casos que é o Order Controller. Esse que está aqui. Também temos outro no web.ts esse eu coloquei de propósito com esse complete flow nós vamos falar também dele daqui a pouco então são casos de controllers enormes esse aqui tem 800 linhas fazendo arredondamento e esse aqui de 314 até esse aqui tem umas 200 linhas na verdade tem menos, é tem umas 200 linhas na verdade um pouco menos mas nós vamos entender o problema que esse controle aqui é pior do que esse eles fazem a mesma coisa mas esse segundo é pior das consequências técnicas nós temos a dificuldade de entender e modificar os endpoints Justamente porque os controllers são muito grandes, eles estão fazendo tudo, eles tem regras de negócio, tem regras de validação, fazem cálculos, fazem consultas no banco de dados diretamente, então fica difícil entender. Você pode ler um controller todo e daqui a pouco você não lembra o que ele está fazendo no início, porque a nossa cabeça não consegue guardar todo esse contexto. Então vai ficando difícil de modificar os endpoints.

**[01:43]** Eu quero até mostrar esse controller logo, porque esse CompleteFlow, eu fiz algo que pode, talvez, pra você parecer que um profissional não faria isso, mas eu já peguei empresas que fazem isso. Já prestei consultoria e mentoria sobre esses problemas. Esse controller, a ideia dele é criar também o pedido, mas ele trabalha com outras verificações. Mas como nós já temos essa função que faz tudo aqui do pedido, esse createOrder, que está ligado a um bar API barra, não lembro como que ele está registrado, é algo assim, bar API barra order. Então, ele está fazendo um pegando os dados verificando se somente admins podem usar enquanto esse aqui usuários comuns ali que estão no site podem fazer a compra que somente para administradores Então ele faz algumas consultas, ele vai lá e faz o mock da request, o mock da response e chama o controller. Eu tenho um controller chamando o outro. Isso pode talvez parecer impossível ou não pouco provável, mas é mais provável do que você pensa. Então eu tenho um acoplamento de um controller com o outro.

**[03:25]** imagina para poder fazer o teste disso ou para poder fazer o controle da regra de negócio porque qualquer mudança que for feita no orderController vai afetar esse outro ele pode deixar de funcionar a qualquer momento imagina pra poder fazer o teste disso, aqui eu já estou fazendo o mock, eu teria que fazer um outro mock do mock que já vai estar sendo feito então nós temos testes muito complexos com muitas responsabilidades quando as vezes não apenas se faz vista grossa, ah não vou mexer nisso não me dá até medo, pesadelo Isso é o que se passa no dia a dia, de forma geral, quando você não tem um conhecimento apurado dos problemas e também não sabe como resolver. Mudanças em regras de negócio afetam o controller diretamente ou até outros controllers nesse caso.

**[04:31]** bagunça geral agora imagine que esse complete flow ele precisa fazer algumas coisas no banco de dados antes do controller 2 como que eu garanto consistência do próprio controller porque aqui eu já estou criando o modo transação dentro deveria pelo menos para poder se eu faço várias carries Então eu teria que fazer alguma coisa no meu SQLDB pra ver se alguém já abriu a transação pra não abrir no inferior. Então a gente acaba tendo que mudar esse objeto, que pode ter consequências nos outros lugares, justamente porque nós estamos fazendo essa violação de camadas.

**[05:23]** Então nós temos um princípio lá do Solid, do Uncle Bob também, você vê esses princípios lá no livro da Clean Architecture A violação do princípio da responsabilidade única, o Single Responsibility Principle Porque a classe deve ter um motivo para a mudança ou a estrutura Não significa que ela tem que fazer uma coisa só, mas se eu tiver que fazer uma mudança no envio de e-mail, tem aqui o e-mail, o service, eu vou ter que mudar o controller. Se eu tiver que fazer uma mudança no cupom, eu tenho que mudar o controller. O controller deveria ter responsabilidade. O motivo para a mudança dele é em relação a receber a solicitação e processar o negócio. Cada um com a sua responsabilidade. Não temos uma definição, um limite entre camadas. Não temos camadas, na verdade. Deveríamos ter uma camada de visualização, o controller estaria aqui e a camada, isso aqui é o MVC. Não temos isso, nem isso.

**[06:39]** Talvez você possa pensar que não, nunca vou fazer isso, mas você chega numa empresa que já está daquela forma que a gente está fazendo ali e você acaba se habituando àquilo, talvez até achando que é normal. Eu já vi isso acontecer várias vezes. São esses os problemas comuns do dia a dia que a gente passa. Temos total dificuldade de reutilizar Regras de negócio, porque tudo está espalhado nos controllers, enfim, tudo é conectado. Testes são complexos, testes são frágeis. Você vai ter que fazer uma série de mocs, ou não faz mocs, ou não faz testes. Enfim. Então, falamos sobre os fetch controllers e violação de camadas.

---

← [Acoplamento ao framework](../m02-problemas-arquiteturais-no-projeto/f417-m02-a03-acoplamento-ao-framework.md) · [Duplicação de código](../m02-problemas-arquiteturais-no-projeto/f417-m02-a05-duplicacao-de-codigo.md) →
