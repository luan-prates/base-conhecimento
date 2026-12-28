---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD - Fundamentos"
aula: 8
titulo: "Desafio de Integração entre Features"
duracao: "02:51"
status: transcrita
conteudo_id: 17772
video_id: "128c0ba2-2d2b-411d-9709-c61cfae686ac"
temas: []
---

# Desafio de Integração entre Features

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD - Fundamentos](fc09-m02-sdd-fundamentos.md)

← [Entendendo Skill mais de perto](../m02-sdd-fundamentos/fc09-m02-a07-entendendo-skill-mais-de-perto.md) · [Detalhes finais da Skill](../m02-sdd-fundamentos/fc09-m02-a09-detalhes-finais-da-skill.md) →

## Resumo da plataforma

### O problema central da integração entre features
O ponto mais frágil em SDD não costuma ser a definição isolada de cada feature, mas a ligação entre elas ao longo da implementação. Um PRD pode descrever várias partes coerentes do produto e, ainda assim, cada uma ser construída em momentos diferentes sem preservar os pontos de contato necessários. O resultado é um sistema em que cada feature funciona sozinha, mas a experiência completa quebra nas transições. Esse problema cresce quando o desenvolvimento ocorre por sessões separadas ou em paralelo.

### Especificação coerente não garante fluxo integrado
Retomando a ideia de PRD e especificações já estabelecida, o fato de duas features fazerem sentido no documento não significa que a implementação vai conectá-las corretamente. A especificação pode dizer que a landing page leva ao login e que o login leva ao dashboard, mas isso só vira comportamento real se essas passagens forem explicitadas como vínculos entre features. Sem essa amarração, o agente tende a tratar cada parte como uma tarefa local. A coerência semântica do documento não basta para garantir continuidade funcional no produto.

### Exemplo: landing page, criação de conta, login e dashboard
Retomando o cenário de landing page e login, a integração exige que a primeira feature já prepare a existência da segunda. Se a landing page oferece criação de conta ou acesso de entrada, ela precisa apontar para o fluxo real de autenticação que será implementado depois. Da mesma forma, o login não termina em “usuário autenticado”; ele precisa conhecer o próximo destino funcional, como o dashboard. O fluxo do usuário é o elo que obriga features separadas a se comportarem como partes do mesmo sistema.

### Como a desconexão aparece na prática
Uma falha comum é o agente gerar a rota `/login` quando implementa autenticação, mas a landing page anterior não conter o link correto para esse caminho. Outra falha é o login funcionar tecnicamente, validar credenciais e registrar que o usuário está autenticado, mas não redirecionar para o dashboard esperado. Em ambos os casos, cada feature cumpre seu objetivo local, porém o produto falha no comportamento de ponta a ponta. O defeito não está na existência das features, e sim na ausência de contratos explícitos entre elas.

### Conexões claras como requisito de implementação
Features precisam declarar não apenas o que fazem internamente, mas também como entregam contexto para as próximas. Isso inclui links, rotas de transição, redirecionamentos, estados esperados após ações do usuário e dependências funcionais entre fluxos. Quando essas conexões ficam implícitas, a IA preenche lacunas com inferência local, o que aumenta a chance de incompatibilidade entre partes geradas em momentos diferentes. Em SDD, integração entre features é requisito estrutural, não acabamento posterior.

### Relação com desenvolvimento paralelo
A discussão anterior sobre desenvolvimento paralelo ganha complexidade exatamente aqui: implementar features em paralelo só é seguro quando os pontos de integração estão definidos com clareza suficiente. Se duas frentes evoluem sem um acordo explícito sobre entradas, saídas e transições, o merge produz funcionalidades isoladas em vez de um fluxo unificado. Por isso, o principal risco não é apenas conflito de código, mas conflito de comportamento entre partes que deveriam cooperar. Minimizar esse risco reduz a necessidade de voltar ao modo manual para orientar a IA passo a passo.

## Transcrição

**[00:01]** Pessoal, como eu estava falando que eu queria mostrar isso mais de perto, que é o seguinte, o que já aconteceu comigo inúmeras vezes, e eu não sei se isso já aconteceu com você, é que você cria um PRD, e esse PRD tem diversas features. Feature 1, Feature 2, e assim vai. E o que acontece? Como essas features são desenvolvidas em sessões diferentes, em momentos diferentes, o grande problema... é que a feature 1 e a feature 2, elas acabam não se comunicando. A gente tem um problema grande aqui nesse aspecto, tá? E eu vou dar um exemplo bem simples. Imagina que eu falo para ele fazer uma landing page, tá? E nessa landing page, eu falo que quando o cara fizer login, ele, sei lá, ele vai cair num dashboard. Ou quando eu estou na landing page, ele vai criar uma conta.

**[00:58]** e essa conta vai cair na feature de login. Se você perceber, aqui é uma feature de landing page, aqui é uma feature de login. Como essa feature foi feita antes dessa feature aqui, como que essa feature aqui consegue preparar o usuário, o agente, para quando ele for criar essa feature aqui, ela esteja linkada com essa? Na maioria das vezes, tá? eu acredito que se você já trabalhou com SDD ou dependendo dos frameworks, vai acontecer coisa mais ou menos assim, ele vai gerar a landing page, aí na hora que ele for gerar o login, ele vai gerar uma rota barra login, mas na landing page não vai ter necessariamente o link certo para o login, ou o que pode acontecer é, depois que o cara fizer o login na feature retrace, que vai ser um dashboard, o cara vai fazer o login, mas quando ele fizer o login vai falar, estou logado.

**[01:52]** mas não necessariamente ele vai redirecionar o usuário para a tela do dashboard. Por quê? Porque essas features, nas especificações, elas existem e fazem sentido, mas na hora da implementação, o que acontece? Elas não se conversam. Esse é o maior calcanhar de Achilles na hora que você vai trabalhar com o SDD, pelo fato de as features têm que ter conexões claras. Então, quando a gente for falar em trabalhar paralelo, eu vou dar mais detalhes, inclusive, criei alguns diagramas, porque, na minha opinião, essa é a maior complexidade que você vai ter ao longo do tempo, que é fazer com que uma feature fale com a outra e elas não fiquem isoladas dentro do sistema, e aí você tem que sair do SDD e ficar lá falando com a IA, porque uma coisa não está falando com a outra.

**[02:43]** A ideia aqui é minimizar esse tipo de problema. Beleza? Então, esse aqui é um parênteses que eu queria trazer para você.

---

← [Entendendo Skill mais de perto](../m02-sdd-fundamentos/fc09-m02-a07-entendendo-skill-mais-de-perto.md) · [Detalhes finais da Skill](../m02-sdd-fundamentos/fc09-m02-a09-detalhes-finais-da-skill.md) →
