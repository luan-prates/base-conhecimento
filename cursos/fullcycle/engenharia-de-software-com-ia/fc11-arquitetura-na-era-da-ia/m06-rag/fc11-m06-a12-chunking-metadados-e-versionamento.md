---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 12
titulo: "Chunking, metadados e versionamento"
duracao: "06:54"
status: transcrita
conteudo_id: 18413
video_id: "8f1f3d5f-b9b6-45e2-bf3d-7e77e20253a9"
temas: []
---

# Chunking, metadados e versionamento

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Pipeline de ingestão inicial](../m06-rag/fc11-m06-a11-pipeline-de-ingestao-inicial.md) · [Gerando chunks com metadados](../m06-rag/fc11-m06-a13-gerando-chunks-com-metadados.md) →

## Transcrição

**[00:01]** Bom, pessoal, no vídeo anterior a gente começou o pipeline de ingestão. A gente ainda não fez um reg de verdade. A gente apenas leu os documentos na pasta Knowledge Base, extraiu o front matter, validou os metadados e garantiu que a base está minimamente organizada para ser processada. Agora entra uma etapa muito importante. Transformar esses documentos em unidades menores de recuperação. É aqui que aparece o chunking. Quando a gente trabalha com REG, normalmente o documento inteiro não vira uma única unidade de busca. Um documento pode ter muitas sessões, muitos assuntos diferentes, regras para planos diferentes, detalhes de cobrança, SLA, segurança, integração, limites e assim por diante.

**[00:48]** Se eu indexo o documento inteiro como um bloco só... A busca pode ficar muito genérica, o sistema até encontra o documento certo, mas talvez não encontre exatamente o trecho certo. Por outro lado, se eu quebro demais o documento, cada pedaço pode ficar pequeno demais e perder o sentido. O chunk pode ter uma frase solta, uma regra sem título da sessão, uma tabela sem contexto ou um trecho que sozinho acaba não explicando nada. Aí... o sistema encontra um pedaço parecido, mas o modelo não recebe a informação suficiente para responder bem. Então, um chunking não é só um detalhe técnico, é uma decisão arquitetural do REG.

**[01:33]** Um chunk é uma unidade que vai disputar espaço na busca. Quando o usuário fizer uma pergunta, o sistema não vai procurar o documento mais bonito, ele vai procurar... Os chunks mais relevantes. Então, se os chunks foram mal definidos, o retrieval já vai começar errado. Imagine a gente criar um documento de SLA. Ele pode ter uma sessão explicando P1, a outra explicando P2, a outra falando de canais de suporte, outra falando de créditos de SLA e outras falando de manutenção programada. Se o usuário pergunta sobre incidente P1 no plano Enterprise, o ideal é que a busca encontre justamente o trecho que fala de P1, o plano Enterprise, o tempo de resposta. Agora, se o chunk misturar P1, P2, P3, manutenção, crédito, SLA no mesmo bloco, a resposta pode ficar confusa.

**[02:28]** Se o chunk tiver só o tempo de resposta de 30 minutos, sem dizer que isso é parte do P1 Enterprise, por exemplo, também fica ruim. Por isso, quando a gente fala em chunking, a pergunta não é apenas qual que é o tamanho que eu coloco. A pergunta melhor é, esse pedaço ainda carrega sentido sozinho? Muitas vezes, chunking por estrutura funciona melhor do que chunking puramente... por número de caracteres. Se o documento está em Markdown, títulos, subtítulos ajudam bastante. Um H2, um H3 pode indicar uma seção lógica. A gente pode quebrar respeitando essas seções e, quando necessário, dividir essas seções grandes em pedaços menores. Também existe a ideia de overlap, que é repetir uma pequena parte do conteúdo entre os chunks vizinhos.

**[03:23]** Isso ajuda quando uma informação importante fica Exatamente na fronteira entre dois pedaços. Mas o overlap demais aumenta o volume, custo de embedding, armazenamento e pode gerar duplicidade na resposta. Então, ele precisa ser usado também com cuidado. Agora, além do conteúdo do chunk, a gente precisa falar dos metadados. A gente falou sobre isso. Metadado é tudo aquilo que ajuda a aplicação a entender de onde aquele chunk veio e quando ele deve ser ou não usado. No nosso projeto, cada documento já tem informações como tenant, product, plan, doctype, version, status e visibility. Quando a gente gerar os chunks, esses metadados precisam acompanhar cada pedaço.

**[04:14]** Não adianta o documento ter metadata se o chunk perde essa informação no meio do pipeline. Lá na frente, quando a gente for buscar no PG Vector, a aplicação precisa conseguir filtrar, por exemplo, apenas documentos publicados, apenas documentos para o produto correto, apenas do tenant correto ou apenas de um determinado tipo. Isso ainda é mais importante ali em sistemas, vamos dizer, reais. Imagina recuperar um chunk de um documento em draft ou recuperar uma regra antiga ou buscar uma informação de um outro tenant. O problema não é só qualidade da resposta, é inclusive segurança, governança e confiança. E aqui entra então o versionamento. O documento muda, política muda, SLA muda, preço muda, regras comerciais mudam.

**[05:06]** Se a base muda e o índice vetorial continua com chunks antigos, o reg pode responder com informação desatualizada. E isso é um dos erros mais perigosos, porque a resposta pode parecer correta, pode trazer fonte, mas a fonte pode ser uma versão antiga. Então a ingestão precisa carregar informações de versão. E mais para frente, também precisa lidar com fingerprint ou hash de documento. A ideia é simples. Se o conteúdo mudou, o sistema precisa saber que aquele conteúdo precisa ser reprocessado. Chunks antigos precisam ser substituídos pelos novos. Nessa fase, a gente ainda não vai implementar toda a indexação automática, mas a gente já vai preparar a estrutura certa. Cada chunk precisa ser um identificador. O arquivo de origem, a seção, os metadados do documento e, idealmente, alguma referência para a versão ou o hash daquele conteúdo.

**[06:01]** Percebe que a gente ainda nem chamou o modelo, ainda nem gerou embedding, mesmo assim, várias decisões importantes já começam a aparecer. Esse é o ponto central do RAG. A qualidade da resposta começa muito antes da pergunta do usuário. Ela começa na forma de como a base foi escrita, depois passa pela forma de como os documentos são carregados, depois como são quebrados e depois metadados que acompanham cada trecho. Só então aí a gente chega em embedding, retrieval e geração. No próximo vídeo, a gente vai colocar isso na prática. A gente vai evoluir o nosso pipeline para gerar chunks com metadados, preservando a origem do documento. A sessão e as informações necessárias para que mais para frente o retrieval consiga trabalhar de forma mais controlada.

---

← [Pipeline de ingestão inicial](../m06-rag/fc11-m06-a11-pipeline-de-ingestao-inicial.md) · [Gerando chunks com metadados](../m06-rag/fc11-m06-a13-gerando-chunks-com-metadados.md) →
