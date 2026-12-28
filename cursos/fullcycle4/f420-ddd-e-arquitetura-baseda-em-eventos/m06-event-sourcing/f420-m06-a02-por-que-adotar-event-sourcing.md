---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "Event Sourcing"
aula: 2
titulo: "Por que adotar Event Sourcing_"
duracao: "04:16"
status: transcrita
conteudo_id: 17862
video_id: "75f3c6e1-ff5c-4bb8-841f-2d9c739f72d4"
temas: []
---

# Por que adotar Event Sourcing_

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [Event Sourcing](f420-m06-event-sourcing.md)

← [Definição](../m06-event-sourcing/f420-m06-a01-definicao.md) · [Event Store](../m06-event-sourcing/f420-m06-a03-event-store.md) →

## Transcrição

**[00:00]** Agora que nós já entendemos o problema que o Event Sourcing resolve, eu gostaria de trazer para vocês de uma forma mais direta, objetiva, alguns cenários e alguns benefícios que nós temos ao utilizar Event Sourcing. Bom, o mais óbvio deles é a auditoria e análise. Agora eu consigo entender o estado, eu consigo restaurar o estado do sistema em qualquer ponto do tempo. Então, se eu quiser saber o que aconteceu ontem com os meus agregados, beleza, eu faço uma query lá no meu Event Sourcing, ou no meu Event Store, melhor dizendo, para o dia de ontem, e eu consigo então entender tudo o que aconteceu ontem com os meus agregados. As informações não são perdidas, elas são totalmente rastreáveis. Nós conseguimos resolver problemas em produção de uma forma mais fácil, porque eu consigo copiar parte do meu Event Store para o meu ambiente de testes e simular o que aconteceu.

**[00:48]** Então hoje, nas nossas aplicações tradicionais que não utilizam Event Sourcing, se eu tenho ali um determinado estado do sistema em que aconteceu um bug, por motivo de bug, eu não entendo aquele snapshot do meu sistema, é muito difícil eu refazer os passos do meu sistema, eu refazer tudo o que aconteceu para chegar naquele estado. Por quê? Porque as informações são perdidas. Geralmente o que nós fazemos é logar, nós temos ali nossas ferramentas de tracing, de logs, porém muitas vezes, primeiro, é difícil, nós fazemos query, nós entendemos tudo o que acontece a partir desses logs. e às vezes nós não temos de fato todas as informações necessárias para fazer esse rastreio. Já com o Event Store, se não, nós conseguimos simular tudo o que aconteceu em produção no nosso ambiente de teste somente copiando uma parte do meu Event Store.

**[01:44]** Nós conseguimos fazer simulações com eventos alternativos, então isso aqui é muito interessante. Se o seu negócio se beneficia de simulações, se nós temos geralmente essas perguntas assim, E se tal coisa acontecesse ao invés disso? Então, nós conseguimos simular essas alternativas de uma forma mais simples, utilizando o Event Sourcing, enquanto em outros sistemas que não utilizam esse padrão, é praticamente impossível. Bem simples, então, nós substituímos eventos por eventos alternativos e verificamos qual é o resultado daquilo, então adicionamos novos eventos e assim por diante. Performance. Todas as nossas operações agora são append-only. Então, antes nós tínhamos que atualizar registros, nós tínhamos que excluir registros, agora não.

**[02:33]** Agora eu simplesmente faço append de eventos. É muito mais eficiente. Claro que as queries se tornam um pouquinho mais complexas, mas geralmente não tanto, porque eu falei para vocês de snapshot. Então, nós carregamos alguns eventos, não todos, a partir daquele snapshot, reconstruímos o agregado. E depois nós simplesmente fazemos o append dos eventos. Isso costuma escalar muito melhor do que outras operações de update, de exclusão e assim por diante. E nós temos também a possibilidade de executar operações de undo e redo. Undo é desfazimento, então quando acontece alguma coisa no meu sistema e eu quero permitir que o usuário desfaça aquela alteração, é muito mais simples. Eu consigo fazer isso com Event Sourcing, porque eu preciso somente ter ali um evento que é o inverso daquilo que aconteceu.

**[03:23]** É claro que isso vai exigir ali codificação e tudo mais, porém a minha arquitetura, a estrutura do meu sistema, os componentes do meu sistema me possibilitam realizar essas operações de refazimento ou então de redo, que é... realizar novamente uma determinada operação, repetir aquela operação, basta que eu copie os eventos que o usuário deseja que sejam refeitos e beleza, eu consigo realizar essa operação de redo. E por fim nós temos aqui também a facilidade para testarmos, porque agora quando eu preciso testar um comando, o que eu verifico se aquele comando foi bem-sucedido é o evento gerado. Se o evento gerado é o evento que eu espero, quer dizer que o comando deu certo, porque o evento agora é o resultado dos meus comandos.

---

← [Definição](../m06-event-sourcing/f420-m06-a01-definicao.md) · [Event Store](../m06-event-sourcing/f420-m06-a03-event-store.md) →
