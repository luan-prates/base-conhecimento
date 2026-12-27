---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Pós implementação"
aula: 1
titulo: "Especificando login para implementação"
duracao: "04:59"
status: transcrita
conteudo_id: 17983
video_id: "19af5a7c-accc-457a-86a2-12834b291e44"
temas: []
---

# Especificando login para implementação

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Pós implementação](fc09-m09-pos-implementacao.md)

← [Avaliação e report gerado](../m08-desenvolvendo-projeto-pratico/fc09-m08-a07-avaliacao-e-report-gerado.md) · [Realizando ciclo completo de imlpementação](../m09-pos-implementacao/fc09-m09-a02-realizando-ciclo-completo-de-imlpementacao.md) →

## Resumo da plataforma

### Ciclo de especificação com implementação e avaliação no mesmo fluxo
A feature pode ser especificada de forma tradicional com o Spec Writer e, em seguida, executada por uma skill que encadeia implementação e avaliação no mesmo ciclo. Esse fluxo reduz a necessidade de reiniciar manualmente a etapa de validação, porque um segundo agente é acionado logo após a implementação. O resultado prático é um processo mais contínuo, em que gerar, implementar e avaliar passam a funcionar como partes conectadas da mesma execução.

### Geração da feature a partir do PRD
O ponto de partida continua sendo o PRD associado a uma feature específica, aqui identificada como feature 02. A saída da especificação é organizada em artefatos distintos, como `spec`, `plan` e `contract.md`, cada um com uma responsabilidade clara. Essa separação permite tratar requisitos, plano de execução e condições de validação como camadas complementares da mesma entrega.

### Especificação técnica do sistema de autenticação
A feature de autenticação foi especificada com foco em back-end e modelagem mais estruturada, aproximando-se de uma abordagem DDD-like com Clean Architecture. Isso aparece em decisões como tratar `UserId` como value object, normalizar e-mail e explicitar regras ligadas a password. Esse nível de restrição não é obrigatório em todos os contextos, mas mostra que a skill pode induzir um estilo arquitetural mais rigoroso, que depois pode ser ajustado conforme a necessidade do projeto.

### Plano de ação em estágios
O `plan` organiza a implementação em pré-requisitos e estágios sucessivos, distribuindo as tarefas ao longo da execução. Retomando a feature de autenticação, essa divisão ajuda a separar construção de domínio, integração, páginas web e verificação sem misturar responsabilidades. Quando a implementação é guiada por etapas explícitas, fica mais fácil acompanhar progresso, dependências e pontos de validação.

### Contrato como base operacional do Harness
O `contract.md` define as condições concretas para que implementação e avaliação ocorram de forma reproduzível. Nele aparecem os `Runtime Services` esperados, como Fastify, Next.js e Postgres, além dos dados iniciais necessários para o cenário de teste. O contrato não descreve apenas o que construir; ele também informa em que ambiente a solução deve rodar e com quais dependências o evaluator deve contar.

### Dados de seed e preparação do teste
Além dos serviços, o contrato pode incluir dados específicos, como um usuário inicial chamado Alice com nome e e-mail definidos. Esses dados funcionam como pré-condições operacionais para que os testes comecem em um estado conhecido. Isso evita ambiguidade na avaliação, porque o agente responsável por validar a feature sabe exatamente quais registros e configurações devem existir antes da execução.

### Gates de qualidade e cobertura do PRD
O contrato também explicita os gates de qualidade que precisam ser executados, consolidando a validação como parte formal da entrega. Em vez de deixar a checagem implícita, o fluxo passa a declarar quais verificações devem rodar e quais partes do PRD precisam estar cobertas. Essa abordagem aproxima especificação e qualidade, porque a definição da feature já inclui os critérios objetivos de aceitação.

### Escopo funcional coberto pelo contrato
No caso da autenticação, a cobertura inclui API HTTP para registro, login, logout e consulta do usuário na sessão atual, além da interface com páginas de registro e login. Retomando o mesmo cenário, o contrato também alcança logout, autenticação na UI e testes E2E do fluxo completo: registrar, entrar, autenticar e sair. Assim, a feature deixa de ser apenas uma descrição funcional e passa a carregar um escopo verificável de ponta a ponta.

## Transcrição

**[00:01]** Bom, pessoal, no vídeo anterior, o que acontece? Nós fizemos o quê? Nós geramos uma especificação, depois a gente pediu para fazer uma implementação, e depois dessa implementação, a gente pediu para ter uma avaliação, ou seja, para ter uma avaliação para ver se tudo deu certo. Agora, a nossa história vai ser um pouquinho mais, entre aspas, automática. E o que é automática? Eu vou gerar a feature normalmente com o Spec Writer. Mas depois, a nossa intenção aqui vai ser utilizar uma outra skill, que é o nosso Implement and Evaluate, tá? Aí nesse caso, a gente tem uma espécie de um orquestrador, não é bem um orquestrador, mas basicamente a gente vai fazer a implementação e depois disso vai chamar um outro agente para fazer a avaliação no mesmo ciclo.

**[00:51]** Sem que eu tenha que iniciar novamente. Ou seja, ele vai chamar um outro agente naquele momento de avaliação, tá? Mas, para a gente começar todo esse processo, o que eu tenho que fazer? Eu tenho que gerar a implementação, gerar uma feature. Então, eu vou colocar aqui, barra, Spec Writer, tá? Vou colocar o meu PRD e vou colocar aqui a minha feature 02, aqui para mim. E aqui... ele vai ter que começar a fazer todo aquele processo de especificação, demora um pouquinho, então vou dar um pause aqui somente para você saber, e aí a gente volta em seguida. E pronto, pessoal, depois de um tempinho, ele gerou aqui a nossa segunda etapa, que é o sistema de autenticação. Então ele gerou aqui o spec, o plan e o contract.md aqui.

**[01:43]** Então se eu clicar agora aqui no meu querido F02, eu vou ver aqui. A minha especificação, deixa eu jogar esse cara aqui de lado, vamos ver, onde eu tenho a especificação do meu sistema de autenticação, né? Ele tá falando de back-end agora, então eu vou ter a back-end domain user, user ID como objeto velho, e-mail pra normalizar, password, ou seja, agora aqui ele tá indo mais pra aquele lado TDD-like, né? Ou seja... muito mais focado em TDD, não, DDD-like com Clean Architecture, tá? Ele tá até restritivo demais, né? Ou seja, fazer com que o User ID seja um objeto velho. Normalmente eu não sou tão purista dessa forma, mas o nosso ponto é que a gente pode ajustar a skill, né? Então ele colocou aqui o que vai precisar.

**[02:33]** Aqui tem o plano de ação, né? Então os pré-requisitos pra rodar. E aí o estágio 1, estágio 2, estágio 3, ele vai até 7. 8, 9, as tarefas, né? Então estágio 4, onde ele entra nas páginas web, basicamente, aqui, né? Depois estágio 5 é a verificação dele. Então, tá aqui feito, e agora a gente tem um ponto mais importante, vamos dizer, né? Que são as novidades do que a gente tá falando aqui de Harness, que é em relação à parte de, do contrato, né? Então, aqui no contrato, eu tenho o meu... Runtime Services, então, o que ele vai imaginar? Que ele vai precisar de um Fastify Service, ele vai precisar de um Next.js, ele vai precisar do Postgres, e para persistir, Ele vai precisar de um usuário Alice, com User, com Name Alice, com e-mail esse.

**[03:27]** Então, ele cria, se você perceber, o que ele vai precisar como dado. Para ele iniciar o processo de teste, inclusive. Então, quando um evaluator for rodar esse cara, ele também vai ver isso. Então, aqui tem as partes de configuração de como isso aqui deve ser, os gates de qualidade que vão ter que ser rodados, ou seja, ele dá um run gates aqui realmente para a gente rodar. E aqui, o que ele vai cobrir que está no PRD. Então, basicamente, ele vai cobrir... HTTP API, ou seja, ele vai ver toda a parte de HTTP de API, ou seja, registrar, e-mails, a parte de login, depois disso ele vai para a parte de logout, depois com o usuário atual, com a sessão atual, se ele consegue acessar, e depois a parte de UI, onde vai ter a página de registro, a página de login, a parte de logout, a parte de autenticação, teste E2E, onde vai fazer o cara entrar, se inscrever, fazer o login e fazer o logout.

**[04:41]** Então esse aqui é o contrato que a gente vai utilizar aqui nesse momento para fazer essa segunda feature aqui. No próximo vídeo, o que a gente vai fazer? A gente vai focar na implementação e avaliação. E aí a gente vai ver com calma como é que esse cara funciona.

---

← [Avaliação e report gerado](../m08-desenvolvendo-projeto-pratico/fc09-m08-a07-avaliacao-e-report-gerado.md) · [Realizando ciclo completo de imlpementação](../m09-pos-implementacao/fc09-m09-a02-realizando-ciclo-completo-de-imlpementacao.md) →
