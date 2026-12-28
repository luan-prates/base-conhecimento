---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Observabilidade"
aula: 6
titulo: "Exibindo os logs no Kibana"
duracao: "06:20"
status: transcrita
conteudo_id: 11321
video_id: "6eda43f1-796b-408e-a2a7-b029533e2a8c"
temas: []
---

# Exibindo os logs no Kibana

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Observabilidade](f336-m24-observabilidade.md)

← [Configurando o Filebeats](../m24-observabilidade/f336-m24-a05-configurando-o-filebeats.md) · [Habilitando log in formato JSON na aplicação](../m24-observabilidade/f336-m24-a07-habilitando-log-in-formato-json-na-aplicacao.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula do nosso curso. Agora nós já temos praticamente tudo configurado para o nosso sistema de monitoramento e observabilidade funcione no nosso ambiente Sandbox. Porém nós esquecemos de alguns detalhes aqui no Docker Compose na aula anterior e eu gostaria de adicioná-los aqui. São coisas simples, porém que farão toda a diferença. Nós vamos colocar aqui as labels, né? Nós vamos colocar por enquanto simplesmente a label FileBitCollector igual a true dentro do Docker Compose da nossa aplicação, aqui dentro do container da nossa aplicação, tá bom? Então labels FileBitCollector igual a true. Dessa forma o FileBit coletará todos os logs gerados por esse container. Caso nós não tivéssemos colocado essa label aqui, não funcionaria.

**[00:45]** E uma outra coisa importante também aqui, não obrigatória, porém que é interessante nós colocarmos que esse container da aplicação depende do FileBit. Assim nós garantimos que a aplicação ela será inicializada somente após o FileBit ter sido inicializado com sucesso. Uma outra coisa que eu gostaria de colocar também, pessoal, é aqui no git ignore eu gostaria de adicionar alguns diretórios e arquivos aqui porque esses diretórios são os diretórios que nós mapeamos, né? Os volumes que nós mapeamos ali na definição dos nossos containers. Portanto esses containers eles criarão arquivos, né? Eles farão escrita nesses diretórios e nós não queremos subir esses arquivos para o nosso repositório, tá?

**[01:31]** Git ignore, dessa forma nós já conseguimos fazer o commit aqui sem nenhum problema. E agora vamos verificar, né? Vamos verificar se a nossa solução de observabilidade está funcionando corretamente. Eu abri aqui o terminal. Primeiramente eu vou navegar até a pasta elastic. Vou dar aqui um docker compose docker compose up menos D para subir todos os containers da nossa elastic stack. São os containers do elastic search, logstash e kibana. Agora que eles já subiram nós vamos também subir o container principal da nossa aplicação. Então aqui no diretório raiz nós vamos dar um docker compose up menos D e vamos esperar que todos os diretórios ou todos os containers, melhor dizendo, sejam criados e que a nossa aplicação já esteja sendo executada com sucesso.

**[02:22]** Vamos navegar aqui até a dmvideos app, que é o container da nossa aplicação. Nós temos aqui alguns erros, o que é normal e esperado, já que nós dependemos de outros containers, né? Agora parece que já estabilizou. Nós temos alguns logs aqui sendo gerados, restando saber se esses logs estão sendo enviados de fato para o kibana, se eles estão chegando lá na ponta final, que é o kibana. Então vamos lá. Nós vamos abrir o navegador e vamos acessar localhost 5601, que é a porta que nós mapeamos para o kibana. Essa daqui é a tela inicial do kibana, que vocês já devem ter observado. Aqui nós temos o menu do lado esquerdo.

**[03:07]** Eu gostaria de abrir aqui, pessoal, a aba discover do nosso menu Vocês podem observar que o kibana nos solicita que seja criado um index pattern. E por que? Bom, o kibana pode ler diversos índices do Elasticsearch, índices com nomes diversos de diferentes aplicações. É por isso que nós precisamos especificar quais são os índices que o kibana fará a leitura. E no nosso caso, pessoal, sempre que o Logstash envia as informações para o Elasticsearch, ele cria índices com o prefixo logstash'. Dessa forma aqui nós garantimos que todos os índices gerados pelo Logstash serão mostrados aqui, serão exibidos aqui no kibana, tá bom?

**[03:56]** Então coloquem aqui logstash', asterisco, que é o nome dos índices, o nome do prefixo que o Logstash utiliza para a criação dos índices. Nós vamos selecionar aqui o campo que define qual é o timestamp do evento, que é o campo timestamp, o próprio kibana identificou esse campo na amostra que ele obteve ali do Elasticsearch. E agora nós vamos criar esse index pattern. Beleza, temos aqui, foi criado com sucesso. E agora nós vamos voltar para a aba discover novamente. Nós temos aqui o search e nós já podemos observar aqui alguns logs. Se nós abrirmos, pessoal, vocês verão aqui informações como, por exemplo, o hostname, o id do agent, o agent type, que é file bit, qual que é a imagem, vocês podem observar aqui que está referenciando a imagem da nossa aplicação mesmo, referenciando o meu usuário, a minha conta, o repositório que nós criamos lá no Docker Hub e a tag da imagem, o nome do container, admvideosapp, e vamos verificar aqui se nós temos a mensagem.

**[04:57]** Qual mensagem do log? Nós temos aqui o message e vocês podem observar que nós temos aqui uma mensagem bastante estranha, mas se nós voltarmos aqui no log nós teremos que esse log aqui se refere a, vamos verificar aqui, exatamente esse log aqui, exatamente essa linha. E aí vocês podem observar que é um pouco estranho que nós temos uma linha aqui no Kibana para cada linha que é gerada aqui na aba logs do Docker Desktop, que é bem estranho, né, é até difícil de nós visualizarmos. Deixa eu melhorar aqui um pouquinho. Se nós clicarmos aqui nesse botão em message, vamos verificar aqui, beleza, nós conseguimos visualizar simplesmente o campo message aqui na tabela, então vocês podem observar que cada uma daquelas linhas que nós observamos lá no Docker Desktop, que são exibidas ali, são uma linha aqui dentro do Kibana, o que não é muito legal para navegação na verdade, porém nós vamos trabalhar nisso daqui.

**[06:03]** Mas nós já conseguimos verificar aqui todos os logs, ou seja, os nossos logs estão de fato chegando até o Kibana, que é o mais importante. Nas próximas aulas nós vamos trabalhar um pouco na visualização desses logs. Eu espero que vocês tenham gostado e vejo vocês na nossa próxima aula.

---

← [Configurando o Filebeats](../m24-observabilidade/f336-m24-a05-configurando-o-filebeats.md) · [Habilitando log in formato JSON na aplicação](../m24-observabilidade/f336-m24-a07-habilitando-log-in-formato-json-na-aplicacao.md) →
