---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain Events"
aula: 10
titulo: "Corrigindo os testes de integração com falhas"
duracao: "09:01"
status: transcrita
conteudo_id: 10894
video_id: "cd181fb9-3915-417a-b107-929d976c7473"
temas: []
---

# Corrigindo os testes de integração com falhas

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain Events](f336-m19-domain-events.md)

← [Adicionando novas dependências ao Unit Of Work e refatorando os testes](../m19-domain-events/f336-m19-a09-adicionando-novas-dependencias-ao-unit-of-work-e.md) · [Publicando eventos no commit das transações](../m19-domain-events/f336-m19-a11-publicando-eventos-no-commit-das-transacoes.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. Na aula anterior, nós trabalhamos na classe Unity of Work, onde nós refatoramos o nosso construtor para que agora a gente consiga receber as dependências necessárias para a publicação de eventos. Então, só para nós relembrarmos, o nosso domínio, ele vai emitir eventos e quando nós realizarmos o commit da transação em que nós estamos trabalhando, nós vamos verificar todos os eventos emitidos e nós vamos chamar os event handlers para cada um dos eventos. Após emitirmos os eventos, após os event handlers manipularem esses eventos e fizerem o que eles devem fazer, nós vamos limpar esses eventos do nosso domínio, beleza? Pessoal, quando nós rodamos os testes após essa refatoração, nós verificamos que os nossos testes de integração falharam, praticamente todos aqui falharam, creio que todos os testes falharam.

**[00:53]** Então, olhando o log, se nós pegarmos aqui o primeiro caso de teste, o createCastMember, nós vamos visualizar a seguinte mensagem, a entidade do tipo domain event requer uma chave primária ser definida. E isso não faz muito sentido, pessoal, porque nós não queremos persistir os eventos no nosso banco de dados. Então, o que está acontecendo aqui é que o Entity Framework, ele mapeia todas as classes relacionadas com as entidades que já foram configuradas. Então, como nós mapeamos, por exemplo, o vídeo, agora o Entity Framework, ele percebeu que nós adicionamos uma nova propriedade, que é a propriedade events, e agora ele está tentando mapear o domain events, ele está tentando mapear essa entidade events, essa propriedade events, na verdade, do tipo domain events.

**[01:47]** Porém, nós não queremos isso, nós precisamos ignorar de forma explícita essa propriedade events de todos os nossos aggregate routes. Beleza? Isso, pessoal, não é nada difícil, é bastante simples, na verdade. Eu vou só fechar aqui o nosso Test Explorer, vou abrir a nossa Solution Explorer, e vou vir aqui até o nosso FC CodeFlix Catalog InfraData EF, que é o projeto com todas as configurações do nosso Entity Framework. E agora nós precisamos trabalhar em todas as configurações das entidades que são raízes de agregação. Quais são, pessoal? Cast Member é um Aggregate Route, outro Aggregate Route é o nosso Category, outro é o January, e outro é o Vídeo.

**[02:37]** Mídia não é um raiz de agregação, tá bom? Então, vamos fechar aqui todas essas entidades e vamos começar com a Category. E como nós definimos que o Entity Framework ignore uma determinada propriedade? Bom, não poderia ser mais simples, pessoal, através do método ignore. Então, bem simples, bem sugestivo, nós chamaremos aqui Category.events, e dessa forma o Entity já ignorou a propriedade events do nosso Category. Eu vou copiar esse trecho de código aqui, pessoal, e vou colar aqui nos nossos outros Configurations. Agora é o January, eu vou só renomear para January, beleza? Eu vou copiar aqui novamente, porque agora eu perdi.

**[03:26]** Isso, o próximo é o Vídeo. Então, vamos lá, aqui no final. Viewed Ignore, eu vou colocar X, porque para os outros estava sendo definido... Na verdade, eu vou colocar Vídeo aqui. Vou até refatorar esses outros aqui, onde nós temos o X, para ficar um pouco mais explícito do que nós estamos tratando aqui. Beleza, perfeito, já está funcionando aqui para o Vídeo. E agora nós precisaríamos também, pessoal, para o nosso Cast Member. Porém, nós não temos aqui um arquivo de configuração para o Cast Member. Nós deixamos que o Entity Framework mapeasse as propriedades de forma default. Então, nós vamos criar aqui uma classe para isso. Agora, nós vamos precisar, de forma explícita, definir as configurações do nosso Cast Member.

**[04:15]** Então, Cast Member Configuration. Beleza? Vamos só copiar aqui esse trecho. Entity Type Configuration. Agora, para o nosso Cast Member. Beleza? Vamos aqui remover todos os uses que nós não estamos utilizando. E vamos implementar a interface, o método configure. E a única coisa que nós precisamos fazer aqui é Builder.ignore. Nós vamos passar aqui um Cast Member. E nós vamos dizer para o Entity Framework ignorar a propriedade Events.

**[05:01]** Perfeito, pessoal. Agora, o que nós precisamos fazer é aqui no nosso DB Context, adicionar essa nova configuração que nós criamos. Então, Cast Member Configuration. Beleza, vamos compilar o projeto aqui para verificar se está funcionando agora. Bom, acho que não tem nenhum erro de compilação. Todos foram bem-sucedidos, todos os projetos. E agora é a hora de nós verificarmos se os testes vão passar ou não. Então, rodando os testes, vamos esperar que executem. Beleza, pessoal. A gente já vê que a maioria dos testes passaram. Temos somente sete testes falhando. Vamos dar uma olhada aqui quais são esses testes. Nós temos aqui na mensagem de erro que era esperado que o nosso Output tivesse um Event, o que não aconteceu.

**[05:59]** Então, se nós olharmos aqui no nosso método Ordering, nós vamos ver que é feito um clone aqui da nossa lista de Cast Members. Beleza? E aqui nós verificamos se o nosso Output é equivalente a essa lista que foi clonada aqui. Qual é o problema disso, pessoal? O Output, ele, na verdade, refere-se à classe ListCastMembersOutput. E nós não queremos, de fato, que o nosso UseCase retorne os eventos nesse Output. Então, não faz sentido nós termos o evento no Output de um UseCase. Não faz nenhum sentido isso. E agora que nós mudamos a nossa classe de domínio, o Output já é diferente da nossa classe de domínio.

**[06:48]** Então, nós não temos essa equivalência. E por causa disso, pessoal, nós vamos ter que comparar a propriedade e a propriedade. Eu sei que isso aqui nos ajuda bastante, porém, neste caso, a gente não vai conseguir utilizar esse BeEquivalentTo. Então, nós vamos ter que colocar para cada uma das propriedades a comparação. Vou comentar aqui. Na verdade, eu já posso remover aqui. Então, eu vou chamar o Output Items e Should Na verdade, eu já posso chamar cada uma das propriedades. Vou colocar aqui Id Should E E agora sim, nós podemos chamar o nosso OrderedList índice e Id Agora nós precisamos fazer isso para as outras 3 propriedades.

**[07:48]** Se nós darmos uma olhada aqui, as propriedades que nós temos são deixa eu só duplicar aqui nome id, name, type e createdAt Então são essas 4 propriedades aqui que nós precisamos validar. Beleza? Agora, name a outra é type Beleza? E por fim, a gente tem createdAt createdAt Beleza pessoal? Agora nós já estamos validando todas as propriedades conforme eu disse, não faz sentido nós compararmos os eventos até porque nós não temos no Output do nosso UseCase os eventos, não faz sentido termos isso e agora nós podemos executar os testes para verificar se está funcionando.

**[08:42]** E é isso pessoal, perfeitamente então todos os nossos testes de integração agora estão passando. Vamos só rodar aqui os testes umitários para nós garantirmos que também continuam funcionando. E é isso não temos mais nenhum erro Beleza pessoal? Espero que vocês tenham gostado e nós nos encontramos novamente na próxima aula.

---

← [Adicionando novas dependências ao Unit Of Work e refatorando os testes](../m19-domain-events/f336-m19-a09-adicionando-novas-dependencias-ao-unit-of-work-e.md) · [Publicando eventos no commit das transações](../m19-domain-events/f336-m19-a11-publicando-eventos-no-commit-das-transacoes.md) →
