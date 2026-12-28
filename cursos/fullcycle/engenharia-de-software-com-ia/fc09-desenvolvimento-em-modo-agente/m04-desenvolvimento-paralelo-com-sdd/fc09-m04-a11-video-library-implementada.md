---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvimento paralelo com SDD"
aula: 11
titulo: "Video library implementada"
duracao: "08:42"
status: transcrita
conteudo_id: 17800
video_id: "000f2b25-3e53-44de-be57-192318f3d2fa"
temas: []
---

# Video library implementada

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvimento paralelo com SDD](fc09-m04-desenvolvimento-paralelo-com-sdd.md)

← [Background processing finalizado](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a10-background-processing-finalizado.md) · [Resolução de conflitos](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a12-resolucao-de-conflitos.md) →

## Resumo da plataforma

### Execução da feature em WorkTree
A Video Library foi implementada em uma WorkTree isolada, o que permite desenvolver e validar a feature sem interferir no trabalho paralelo de outras branches. Retomando o uso de WorkTree já estabelecido, o ponto novo aqui é a validação da entrega dentro desse ambiente isolado, inclusive com branch própria e histórico de commits separado. Esse isolamento ajuda a inspecionar o resultado final da feature como uma unidade fechada. Também deixa mais claro quais problemas pertencem à implementação e quais pertencem ao ambiente de execução.

### Relatório de execução orientado por critérios de aceitação
A entrega foi registrada com um relatório que lista critérios de aceitação atendidos, testes executados, integrações entre features, desvios arquiteturais e falhas não bloqueantes. Esse formato transforma a saída do agente em evidência auditável: não basta dizer que terminou, é preciso mostrar o que foi validado e onde houve limitação. O valor prático está em permitir revisão rápida da feature sem reabrir todo o contexto da implementação. Quando há desenvolvimento paralelo, esse relatório também reduz ambiguidade no handoff.

### Cross-feature integration na Video Library
A biblioteca não foi validada isoladamente apenas como interface; ela também foi verificada em integração com capacidades já produzidas por outras features, como metadata e thumbnail. Retomando a regra de ouro das integrações, o que importa aqui é confirmar que a biblioteca consome corretamente os contratos já disponíveis e renderiza os dados esperados. Isso aparece quando os vídeos são listados com thumbnail e estado coerente. A feature passa a ser avaliada pelo comportamento integrado, não só pela renderização estática.

### Deviations por mudança de framework
Um desvio arquitetural apareceu na `server action` `submitLibraryPreference`, que passou a aceitar um único argumento por causa de uma exigência específica do Next 16. Desvio, nesse contexto, não é erro: é uma alteração consciente em relação ao plano original para acomodar restrições reais do framework. Registrar isso evita que a diferença pareça arbitrária durante revisão ou merge. Também preserva o raciocínio técnico que justificou a mudança.

### Soft fail e pre-existing failure em validação de browser
A validação encontrou problemas de sessão e limpeza de cookie ao acessar `/app`, o que foi classificado como `soft fail` e, em outro momento, como `pre-existing failure`. Essas classificações já foram definidas anteriormente; o ponto novo aqui é sua aplicação concreta em testes de interface com autenticação. Quando o browser não consegue limpar ou reaproveitar corretamente a sessão, o teste pode falhar sem que a feature esteja funcionalmente errada. Separar falha de ambiente de falha de implementação evita bloquear a entrega por um diagnóstico incorreto.

### Playwright CLI como estratégia mais estável
Os problemas observados com sessão e cookies reforçam uma diferença operacional importante: executar testes pelo Playwright CLI tende a ser mais previsível do que depender de interação visual em preview ou browser acoplado ao ambiente. O ganho não está apenas na automação, mas na redução de estados persistentes difíceis de controlar manualmente. Em cenários com login, redirecionamento e cookies, essa previsibilidade reduz falsos negativos. Por isso, a validação manual continua útil, mas não deve ser a única fonte de confiança.

### Regeneração do Prisma Client no ciclo de execução
A execução exigiu regenerar o Prisma Client sempre que o ambiente era refeito. Isso indica uma dependência operacional entre a aplicação, a versão usada de Next e a camada de acesso a dados. O efeito prático é que parte da validação depende de um passo de preparação do ambiente, não apenas do código da feature. Ignorar esse detalhe pode produzir erros que parecem funcionais, mas são apenas consequência de build ou geração incompleta.

### Fluxo funcional validado na interface da biblioteca
A verificação funcional percorreu o caminho real de uso: registro, entrada em `/app`, visualização da biblioteca, presença da drop zone, listagem dos vídeos e ações por card. A biblioteca exibiu thumbnail por item, opções como `Open`, `Rename` e `Edit description`, além de modos de visualização como grid, list e vídeos recentes. A persistência também foi checada com refresh da página, o que confirma que o estado não era apenas transitório em memória. Esse tipo de validação cobre comportamento de produto, não só renderização inicial.

### Upload com processamento parcial
O upload do vídeo foi validado mesmo sem a feature de background processing concluída. O comportamento esperado, nesse estágio, é o vídeo aparecer na biblioteca, ter thumbnail extraída e permanecer em estado de validação sem avançar para etapas posteriores. Isso mostra como uma feature pode ser considerada correta dentro do seu contrato atual, mesmo quando depende de capacidades futuras para completar o fluxo. O importante é que a interface reflita honestamente o estado parcial do processamento.

### Limites de contexto e controle por step
Quando o agente entra em loop de tentativa e correção, a janela de contexto passa a ser um recurso operacional crítico. Retomando a discussão de orquestração e Harness, o avanço aqui é a relação direta entre limite de tokens e necessidade de restringir o trabalho por step. Quanto mais difuso o escopo de cada etapa, maior a chance de desperdício de contexto e degradação da execução. Limitar ações por fase melhora rastreabilidade, reduz repetição e facilita validar onde um problema realmente surgiu.

## Transcrição

**[00:00]** Bom, pessoal, somente para colocar então, Voltamos aqui nos processos de desenvolvimento. Se a gente olhar aqui, a gente tem a tarefa 12 que ele está desenvolvendo aqui ainda, que é implementando o painel de administração. E aqui a gente está vendo ele fazer a navegação e provavelmente testando as coisas aqui, barra admin, barra users. Aqui ele está trazendo usuários, 50 por página. E ele está trabalhando aqui, fez logout, ele vai verificar. Eu tinha olhado aqui em alguns momentos onde ele estava sofrendo um pouco para trabalhar com o browser aqui. Isso pode ter sido coisas referentes, inclusive, ao Cloud Desktop. Eu senti que ele estava, como que eu posso dizer, com problemas de sessões e cookies na hora de limpar a sessão e coisas desse tipo.

**[00:52]** Mas ele está ali. Ele fez o logout e relogou aqui com admin .e2e.local e ele está desenvolvendo aqui essa parte aqui. Vamos ver o que ele trabalha, o que ele está fazendo. Vou olhar aqui seções, logs de seção. Está aqui aparecendo os logs do que ele estava fazendo e aparentemente esse cara aqui está rodando. Vamos para o outro cara aqui que é a implementação da Video Library. Esse cara aqui, o que acontece? Ele... fez o relatório e aparentemente ele terminou. Então, vamos olhar aqui o que ele colocou. Feature Video Library, ele fez quatro commits, aqui está o branch que ele criou, está com esse nome esquisito porque eu não pude dar nome ao WorkTree, limitação aqui provavelmente no caso aqui do Cloud Desktop, mas o que acontece?

**[01:44]** Ele mostra todos os critérios de aceitação que ele fez, inclusive colocando quais são os testes. Cross Feature Integration, ou seja, O metadata com o thumbnail conseguiu fazer o render e etc. Os vídeos puderam ser pegos ali do status do reset. E aqui, deviations, ele colocou aqui que ele adicionou single argumento em relação à submit library preference. Server action, basicamente, ele mudou porque alguma mudança específica em relação ao Next 16 aqui no caso. Soft fails é quando ele acessou o barra app para fazer um smoke check o browser ali ele não conseguiu fazer o bypass do baseado na feature 02 com o cookie ele não conseguiu fazer a limpeza do cookie, eu acho que foi isso então que eu vi ele apanhando uma hora para ele fazer isso, provavelmente deve ser difícil dentro desse ambiente que ele está trabalhando, por isso que eu gosto muito de usar o Playwright CLI, a gente evita alguns desses tipos de problema em relação à persistência de cookie e tudo mais. Notas de ambiente.

**[02:58]** Toda vez que é refeito as coisas, ele tem que... O ponto Prisma tem que ser refeito. Na realidade, é algo referente ao Next e ao Prisma dessas versões, tá? Então, ele trouxe aqui as fases que ele fez, os status e... a parada aqui rolando. Que ele utilizou o Playwright, né? Provavelmente ele trabalha com o Playwright quando ele mostra ali no browser, ali pra você, Essa parada aqui quando eu coloco o preview. É uma coisa interessante que ele traz, Quando ele mesmo criou um SVG, né? Pra conseguir, como que eu posso dizer? Colocar ali como thumbnail e coisas desse tipo. Então aqui normalmente ele traz alguns artefatos que ele acabou colocando. Então eu vou colocar aqui pra ele.

**[03:45]** Rode o sistema pra eu verificar como ficou. Vou dar um Enter aqui. Ou seja, eu estou tentando fazer um teste básico pra eu conseguir olhar. Perceba que ele ainda está trabalhando naquela feature ali pra gente. Então, está gerando o Prisma Client de novo, que ele precisa. E o importante de tudo isso, galera, é que ele está rodando dentro de uma WorkTree. Então, isso aí é um ponto importante. Aqui provavelmente novamente chega naquela parada dos cookies, ele realmente está apanhando Com os cookies, eventualmente eu mesmo vou querer fazer o teste manual pra inclusive ver isso aqui, provavelmente, é limitação.

**[04:32]** Isso estava acontecendo em outras sessões. Aqui também vamos ver se está rodando aqui, aqui ele está colocando que Como que eu testo? Eu abro o servidor nessa página, entro no register, coloco um e-mail e senha, vai cair na página app, arrasto um vídeo, pode ser o sample vídeo teste pra popular a biblioteca, cada card vai mostrar um thumbnail, onde eu tenho a opção de rename, descrição, no header da biblioteca e tudo mais. E me avisa quando terminar. E eu vou colocar aqui pra ele. Por que você não testa? Está dando erro? Qual erro?

**[05:21]** Basicamente, provavelmente, tem rolo aqui com o Playwright. Outra coisa que... Bom, pronto, vou testar de verdade. E aqui ele está emperrado realmente com essa história do cookie aqui pra gente. Uma outra coisa que eu não tô discutindo nesse momento com vocês, e a gente vai falar isso na parte de Harness, é a janela de contexto, compactação, que a gente sabe que é extremamente importante, principalmente quando ele fica no loop e você tem, sei lá, 200 mil tokens apenas pra trabalhar, então isso é um ponto importante e que muda completamente o jogo, e por isso que na parte de Harness a gente tem que conseguir limitar a quantidade de coisas que ele vai fazer por step pra gente validar esses tipos de coisa, tá? Ele está falando que ele está com erro de navegador ali pra ele mesmo. Então, agora ele deve ter ajustado.

**[06:08]** Vamos ver esse cara navegar agora aqui pra ver se essa parada funciona. Vou deixar ele criando a conta. Vou dar uns pauses aqui somente pra gente não ficar perdendo tempo. Olha aqui então. Ele falou que ele não estava conseguindo por conta de uma bug que ele considerou pré-existente. Provavelmente foi em relação à sessão quando redireciona pra pegar o cookie. Ele falou que reajustou. E redirecionou ali de verdade para a aplicação. Então, Ele colocou tudo funcionando, a página renderizou, a library funcionou, O drop zone está ali com o header da página, e eu tenho aqui os meus vídeos aqui. Agora ele falou que vai testar a grid, com o list, Os vídeos recentes, etc. E ele falou que persistiu, Ele vai dar um refresh para verificar se essa persistência aqui funcionou.

**[07:04]** E etc. Então, vamos ver como é que funciona essa parada aí. E agora chegou a hora, galera. Ele falou que vai fazer o upload pra ver se o vídeo vai aparecer ali. Mas lembrando que a gente sabe que não tem o background Processing ainda pra processar o vídeo e acontecer todas aquelas coisas ali. Mas ele falou que vai fazer o upload aqui pra gente e provavelmente ele vai fazer O upload por baixo dos panos porque ele não Consegue pegar o mouse e arrastar alguma coisa, tá? Então, ele falou que o vídeo foi carregado com sucesso, o thumbnail extraído, E agora está aqui na parte de validando, e realmente está aqui, Validando, mas ele não vai conseguir passar provavelmente dessa etapa, Pelo fato de a gente não ter a tarefa em background.

**[07:50]** Então, apareceu ali, lista de view ativa, laranja, o vídeo demo que apareceu, Que ele colocou, a thumbnail ele pegou do vídeo. O badge de validação está aparecendo, O drop zone sempre está visível para eu poder colocar vídeo, Isso foi uma especificação nossa, Eu poderia ter pedido. E agora ele está abrindo ali, open, Rename e edit description, caso ele queira trabalhar. Basicamente, Ele está passando ali pelos testes de aceitação, tudo que tinha pedido, basicamente, Aqui fez, e ele corrigiu um bug que estava pré-existente, Que estava fazendo... um problema de cookie de sessão que aconteceu ali. Se eu quiser testar, eu posso testar daqui pra frente. Galera, legal. Próximo vídeo a gente vai tentar falar sobre conflitos.

**[08:37]** Vamos ver se vai ter conflito no meio dessa história. Vamos nessa.

---

← [Background processing finalizado](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a10-background-processing-finalizado.md) · [Resolução de conflitos](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a12-resolucao-de-conflitos.md) →
