---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Google A2A"
aula: 2
titulo: "Agent Cards e Descoberta"
duracao: "12:19"
status: transcrita
conteudo_id: 18614
video_id: "ce9dcbdf-4720-4009-a89c-ce66541e668a"
temas: []
---

# Agent Cards e Descoberta

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Google A2A](fc16-m06-google-a2a.md)

← [Agent-to-Agent: O Manifesto](../m06-google-a2a/fc16-m06-a01-agent-to-agent-o-manifesto.md) · [Ciclo de Vida da Task part 1](../m06-google-a2a/fc16-m06-a03-ciclo-de-vida-da-task-part-1.md) →

## Resumo da plataforma

### Descoberta padronizada com RFC 8615
A descoberta de agentes no A2A usa a convenção de well-known URIs definida pela RFC 8615. Em vez de exigir configuração manual ou documentação humana, o cliente sabe exatamente onde procurar o contrato público do agente. Essa escolha reduz ambiguidade operacional e reaproveita uma convenção já consolidada em segurança e identidade na web, como ocorre com OpenID Connect e `security.txt`.

### Caminho oficial `/.well-known/agentcard.json`
O Agent Card precisa estar exposto no caminho exato `/.well-known/agentcard.json` e ser servido por HTTP GET com `Content-Type: application/json`. Esse detalhe não é cosmético: qualquer variação de nome ou estrutura quebra a descoberta automática, porque o cliente depende de previsibilidade absoluta. O card pode ser público para descoberta, enquanto os endpoints operacionais descritos nele continuam protegidos por autenticação forte.

### Cache e ETags para o Agent Card
O Agent Card é um documento consultado com frequência por clientes, gateways e catálogos, então o custo de descoberta precisa ser controlado. Cabeçalhos HTTP de cache e ETags permitem reutilizar versões já conhecidas e validar mudanças sem baixar o JSON inteiro a cada consulta. Isso reduz latência, evita carga desnecessária na infraestrutura e mantém o contrato de descoberta eficiente em escala corporativa.

### Metadados centrais de identidade
Os campos `name`, `description`, `version`, `url`, `provider` e `documentationUrl` formam a camada básica de identidade do agente. `name` e `url` identificam o serviço e seu endpoint operacional; `version` organiza evolução do contrato; `provider` informa quem mantém aquela inteligência; `documentationUrl` atende auditoria e inspeção humana. `description` tem um papel especialmente importante porque a descoberta não é apenas sintática: clientes automáticos e LLMs dependem de semântica textual para inferir adequação funcional.

### Semântica textual como critério de descoberta
A seleção de um agente não depende só de nomes de campos, mas da qualidade semântica das descrições publicadas no card. Uma `description` vaga ou genérica dificulta a escolha automática, enquanto uma descrição precisa melhora roteamento, matching e decisão de uso. Em cenários como logística e estoque, o cliente decide com quem falar antes de criar uma Task analisando o que o agente declara fazer e em quais limites.

### Skills, tags e examples
Retomando o cenário de descoberta já estabelecido, a lista de `skills` é onde o cliente verifica se o agente é semanticamente adequado para a demanda atual. Cada skill declara uma tarefa específica com identificador, nome e descrição detalhada, incluindo escopo e limitações para evitar erro de contexto. `tags` ajudam indexação e filtragem em catálogos, enquanto `examples` funcionam como pistas operacionais para clientes automáticos e LLMs entenderem melhor quando aquela skill deve ser escolhida.

### `inputModes` e `outputModes`
Os campos `inputModes` e `outputModes` explicitam os formatos de entrada e saída aceitos por cada skill. Eles existem para evitar tentativa e erro na integração: o cliente sabe antes da chamada se deve enviar PDF, texto puro ou outro formato suportado. Esse contrato reduz incompatibilidades de payload e melhora previsibilidade no consumo automatizado.

### Capabilities do card
As `capabilities` não descrevem tarefas de negócio, mas recursos técnicos globais suportados pela infraestrutura do agente. Flags como `streaming`, `pushNotifications` e `stateTransitionHistory` informam como a comunicação pode acontecer e qual nível de observabilidade operacional está disponível. Declarar uma capability é assumir compromisso real de sustentação em produção; por isso, o card deve refletir apenas o que o ambiente consegue manter com consistência.

### Authentication alinhada à OpenAPI
O bloco `authentication` reaproveita esquemas de segurança já consolidados na OpenAPI, o que facilita interoperabilidade com API Gateways e clientes existentes. Bearer Token com OAuth 2.0 ou OpenID Connect continua sendo a opção mais comum em integrações modernas, enquanto API keys e mTLS atendem cenários com requisitos diferentes de confiança e criticidade. O valor prático desse alinhamento é eliminar tradução semântica entre o contrato de descoberta e a infraestrutura de segurança já usada pela organização.

### JWS e JWKS para integridade do card
A assinatura do Agent Card com JWS protege o próprio documento de descoberta contra adulteração em trânsito. O provedor assina o JSON e publica as chaves públicas em um endpoint JWKS; o cliente recupera essas chaves e valida a autenticidade antes de confiar no conteúdo. Esse mecanismo é especialmente importante quando o tráfego passa por gateways, marketplaces ou ambientes multi-tenant, onde a integridade do card deixa de ser uma suposição e passa a ser um requisito verificável.

### Leitura prática de um card real
Um card de um analisador de documentos mostra como o contrato se traduz em decisão operacional. O cliente encontra o nome do agente, verifica a versão, localiza o endpoint base, observa que há suporte a streaming, identifica Bearer Token como requisito de autenticação e confirma que a skill aceita PDF e produz resumo em texto. Antes mesmo de criar uma Task, já é possível decidir se esse agente é o candidato correto para a demanda atual.

## Transcrição

**[00:01]** Pessoal, sejam bem -vindos. Hoje nós vamos entrar em um pilar absolutamente crítico no ecossistema do 8 -way, que são os agent cards e também, obviamente, os mecanismos de descoberta autônoma. Até aqui, pessoal, a ideia de agentes inteligentes conversando entre si pode ter parecido um conceito abstrato ou puramente teórico. Mas quando trazemos isso para a realidade da engenharia de software e da arquitetura corporativa, uma pergunta prática, imediata, ela surge na nossa cabeça, que é como que um agente descobre que outro agente existe? Mais do que isso, como ele compreende o que o outro agente é capaz de fazer e decide se vale a pena interagir com ele? Exatamente para resolver esse desafio técnico que existe o Agent Card.

**[00:49]** Pensem nele como uma identidade pública. E no final, gente, é o cartão de visitas estruturado de um agente. Ele expõe metadados fundamentais, capacidades operacionais, tarefas específicas que ele sabe executar e as regras de segurança para o acesso. E ao longo desta aula, nós vamos analisar a fundo a anatomia desse documento e entender como ele viabiliza a verdadeira descoberta autônoma em ambiente de produção. Nossa agenda de hoje é estruturada para transformar esse conceito em engenharia prática. Então, simples como o seguinte, vamos analisar a base normativa do protocolo, que é a RFC 8615, responsável pela padronização de caminhos conhecidos na web, os chamados well -known.

**[01:35]** Well -known, o R -I -L, tá? O R -I -S. Em seguida, veremos o caminho oficial, exato, onde esse card precisa ser exposto na internet, tá? Para que seja localizado. Depois faremos uma autópsia completa na anatomia do Agent Card, dividindo nossa análise em três grandes blocos estruturais. A identidade de metadados básicos, as chamadas skills, que representam as tarefas granulares que o agente declara saber executar, e as capabilities, que são os recursos técnicos globais que a infraestrutura dele suporta, como o stream de dados. Por fim, fecharemos o encontro abordando segurança, detalhando os esquemas de autenticação suportados e o uso de criptografia para garantir a integridade do card.

**[02:24]** Bem, vamos começar estabelecendo uma premissa de arquitetura muito saudável. O ecossistema AG Trade não tenta reinventar a roda quando o assunto é descoberta de serviços. Em vez de criar um protocolo proprietário complexo, ele se apoia diretamente na RFC 8615. Esse é um padrão de mercado altamente consolidado desde 2019. que define o uso de caminhos fixos e previsíveis sob o prefixo .elnom. Se você já trabalhou com segurança e identidade na web, certamente já cruzou com esse padrão. Exatamente o mesmo mecanismo utilizado pelo OpenID Connect para expor configurações de provedores de identidade ou pelo mercado de segurança cibernética Para publicar arquivos como security.txt. Ao adotar essa mesma convenção para o arquivo agentcard.json, O protocolo garante que qualquer cliente ou gateway possa descobrir as capacidades de um agente realizando uma requisição HTTP simples, sem depender de documentações externas legíveis apenas por seres humanos.

**[03:28]** Então, entendendo a norma, vamos ao detalhe de implementação do caminho oficial. O arquivo de metadados deve estar obrigatoriamente acessível através de uma requisição HTTP GET apontada para o caminho exato contendo o hífen. barra .elnon barra agentcard.json Atenção, olha só pessoal, atenção de engenharia aqui, tá? Qualquer variação na grafia, como os apontos, os underlines, o nome do arquivo, violará o protocolo e quebrará a descoberta automática do sistema. O servidor deve responder esta chamada com o content type application/json. Um detalhe crucial de governança e segurança é que, embora o agentcard em si precise ser um documento que permite uma descoberta livre, os endpoints das APIs operacionais que ele descreve dentro do JSON podem e geralmente devem exigir autenticação estrita.

**[04:23]** Antes disso, pensando em performance em escala corporativa, esse arquivo deve ser cacheado agressivamente usando cabeçalhos HTTP padrão e ETags, evitando sobrecarga desnecessária na sua infraestrutura de servidores. Vamos agora abrir esse JSON e examinar a anatomia dos metadados centrais de identidade, que representam a linha de frente do contrato técnico. O campo name faz uma string única que identifica o serviço de forma clara no ecossistema, como document-analyser. Acompanhando o nome, temos o campo description, que fornece uma explicação concisa e textual do propósito do agente. servindo como uma descrição funcional de alto nível.

**[05:09]** Essa parte é super importante porque quando a gente trabalha com LLM, com inteligência artificial generativa, é tudo sobre semântica. Aqui esse ponto é significativamente crítico quando a gente fala de descoberta. E o controle de ciclo de vida é determinado pelo campo version, onde a especificação recomendada recomenda fortemente o uso de versionamento semântico tradicional. O campo URL... dizendo endpoint base onde todas as interações operacionais de fato acontecerão. Completando essa sessão estrutural, temos o objeto provider, que detalha a organização responsável pela manutenção daquela inteligência e o documentation URL, um link operacional voltado para desenvolvedores humanos que precisam auditar o comportamento do sistema fora da automação.

**[06:02]** Documentation, isso, tá certo. Boa. Avançando no arquivo, encontramos a propriedade skills, que podemos classificar como os átomos de capacidade do agente. Um skill é uma declaração formal de uma tarefa específica que o agente domina e sabe executar com sucesso. É lendo essa lista que o sistema cliente decide se O agente receptor é semanticamente adequado para a demanda atual. Cada skill possui um identificador único, um nome legível e uma descrição minuciosa, que deve deixar explícito o escopo de atuação e, crucialmente, as limitações do modelo para evitar falhas de contexto. O array de tags auxilia na indexação e filtros em catálogos de agentes, enquanto os exemplos funcionam como poucas demonstrações de uso para orientar as decisões de LLMs clientes.

**[06:57]** Na ponta de engenharia de dados, os campos input modes e output modes, eles amarram rigidamente os formatos aceitos e produzidos, como PDF e texto puro, garantindo previsibilidade total antes do tráfego de dados começar. Agora, diferentemente das skills que mapeiam tarefas de negócios granulares, O bloco Capabilities declara os recursos técnicos e operacionais que a infraestrutura do agente suporta em nível de protocolo. Aqui tratamos de recursos opcionais da especificação A2A, que mudam a forma como a comunicação ocorre no nível de transporte. Por exemplo... A flag boolean stream sinaliza se o agente suporta o envio progressivo e respostas via SSE.

**[07:44]** O campo push notifications indica se o agente aceita o URL de callback para notificar de forma assíncrona quando o processamento longo terminar. Já o state transition history confirma se o agente mantém trilhas detalhadas das mudanças de estado das tarefas para fins de auditoria técnica. Como líderes técnicos, pessoal, lembre-se... É importante a gente lembrar, habilitar uma capability é assumir um compromisso severo de sustentação e infraestrutura. Configura apenas o que o ambiente de produção consegue manter com consistência. Nenhum desenho de arquitetura corporativa avança sem uma estratégia rigorosa de segurança. O bloco authentication do Entity Card resolve isso herdando diretamente os esquemas de segurança consagrados na especificação OpenAPI.

**[08:34]** Isso significa que ferramentas de API Gateway e clientes existentes conseguem interpretar essas diretrizes de forma nativa, sem necessidade de tradução. O card expõe um array de esquemas suportados, permitindo flexibilidade para o cliente escolher o método mais adequado. O padrão ouro em integrações modernas continua sendo o esquema Beryl e Talk, integrado a fluxos robustos de OAuth 2 ou OpenID Connect. Para cenários cooperativos internos simplificados, apenas chaves de API passadas, encabeçados ou parâmetros de consulta são amplamente aceitos. Para ambientes de altíssima criticidade e arquitetura de confiança zero, o protocolo prevê o suporte a MTLS, transformando certificados digitais em identidade criptográfica de ponto a ponto.

**[09:26]** Para elevar ainda mais a barra de segurança e topologias complexas, o protocolo traz um recurso avançado opcional, a assinatura digital do próprio JSON, utilizando a especificação JWS. Por que isso importa? Em cenários onde o tráfego passa por múltiplos gateways ou marketplaces públicos, um atacante poderia interceptar a requisição e adulterar o conteúdo do JSON para redirecionar as chamadas operacionais para um servidor malicioso. O JWS elimina esse risco mitigando ataques de man-in-the-middle. O provedor do agente assina o JSON de forma criptográfica e Publica suas chaves públicas em um endpoint padronizado pelo tipo JWKS. O cliente busca essas chaves e valida a autenticidade do card antes de interagir.

**[10:13]** A decisão arquitetural aqui é clara. Para ambientes de rede privada bem delimitados, isso pode ser... Isso pode ser preciosismo desnecessário, mas para arquiteturas multi-tenant ou ambientes abertos é requisito indispensável. Então, para consolidar tudo o que discutimos teoricamente até agora, vamos observar como essa estrutura se manifesta de forma prática e limpa em um arquivo de resumo real. Na tela temos o contrato de um analisador de documento real. Notem o... O perfeito alinhamento dos conceitos, o nome de identificação no topo, a versão explícita sinalizando estabilidade, o endpoint base apontando para API operacional e as capacidades de infraestrutura declaradas de forma transparente, indicando suporte nativo a streaming, mas sem notificações push nativas.

**[11:09]** Logo abaixo, vemos a existência explícita de um token do tipo barrier. No bloco de autenticação e, finalmente, a listagem de suas habilidades funcionais, amarrando a entrada de arquivos PDF à entrega de resumos em texto limpo. É essa simplicidade estrutural que confere elegância ao protocolo, entregando um contrato enxuto, porém extremamente poderoso. Então, chegamos ao fechamento da nossa aula com a tese central muito clara. EGIT Card é o coração do ecossistema de descoberta dinâmico do ecossistema AD2AD. Ele é a ferramenta técnica que permite qualquer sistema responder com precisão a quatro perguntas existenciais críticas.

**[11:54]** Quem é o agente com quem eu estou me conectando? Quais tarefas de negócio ele é legitimamente capaz de executar? E quais recursos operacionais e de infraestrutura sua plataforma suporta? E, crucialmente, quais regras de segurança eu preciso cumprir para iniciar essa conversação. Bem, na próxima aula a gente vai falar do ciclo de vida da TESC, tá bom?

---

← [Agent-to-Agent: O Manifesto](../m06-google-a2a/fc16-m06-a01-agent-to-agent-o-manifesto.md) · [Ciclo de Vida da Task part 1](../m06-google-a2a/fc16-m06-a03-ciclo-de-vida-da-task-part-1.md) →
