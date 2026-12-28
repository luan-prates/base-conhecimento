---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvimento paralelo com SDD"
aula: 2
titulo: "Regra de ouro em integrações entre features"
duracao: "03:40"
status: transcrita
conteudo_id: 17791
video_id: "7496c52e-edeb-4b7e-afdc-e4e9f7b1ea42"
temas: []
---

# Regra de ouro em integrações entre features

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvimento paralelo com SDD](fc09-m04-desenvolvimento-paralelo-com-sdd.md)

← [Integração entre features](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a01-integracao-entre-features.md) · [Gerando features em batch com subagentes](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a03-gerando-features-em-batch-com-subagentes.md) →

## Resumo da plataforma

### Contrato entre features
Uma integração entre features pode ser tratada como um contrato explícito entre quem provê dados e quem consome esses dados. Retomando o cenário de `Video Upload Feature`, ela expõe artefatos como `file path` e metadados, enquanto a `Background Processing Feature` depende exatamente dessas saídas para continuar o fluxo. Esse contrato importa porque a integração deixa de ser implícita e passa a ser verificável no desenho do sistema. Quando a relação de `provides` e `consumes` está clara, a dependência entre features também fica clara.

### Grafo de dependências a partir de provides e consumes
O grafo de dependências entre features nasce da direção do consumo. Se `Background Processing` consome dados produzidos por `Video Upload`, então `Processing has a dependency on Video Upload`. Essa leitura evita ambiguidade arquitetural, porque a dependência não é inferida por proximidade funcional, mas pelo fluxo real de informação. Em termos práticos, quem consome precisa conhecer e alcançar o contrato exposto por quem provê.

### Teste de integração derivado do consumo
Cada relação de consumo deve gerar um teste de integração entre features. Lembra daquele `file path` produzido no upload? Aqui ele deixa de ser apenas uma saída declarada e vira condição verificável: a feature consumidora precisa demonstrar que recebe esse dado e consegue usá-lo no fluxo seguinte. O teste não valida apenas componentes isolados; ele valida que o contrato atravessa corretamente a fronteira entre duas features.

### Critério de aceitação como teste E2E
Quando o consumo representa uma etapa relevante do fluxo, o critério de aceitação pode assumir a forma de um teste E2E. No exemplo, `The Video Uploaded Actually Reaches the Processing Pipeline` verifica que o vídeo enviado realmente chega à pipeline de processamento. Esse tipo de teste confirma o handoff entre as duas features, isto é, a passagem efetiva de responsabilidade e dados de uma para a outra. Sem essa verificação, a integração pode parecer correta no desenho e falhar no comportamento real.

### Regra de ouro para integrações
A regra operacional é simples: toda feature que consome algo precisa de um teste garantindo que ela chega ao destino final esperado dessa integração. O foco não está apenas em declarar a dependência no PRD, no documento ou no framework, mas em provar que a comunicação entre as features acontece de ponta a ponta. Isso reduz a chance de duas partes aparentemente compatíveis não se encaixarem na implementação. Em sistemas com desenvolvimento paralelo, essa regra funciona como proteção mínima contra contratos quebrados entre equipes ou módulos.

## Transcrição

**[00:00]** Agora que você entendeu o básico, vamos dizer assim, de como que essas gerações, essas áreas são geradas, principalmente com essas integrações, eu tenho mais um exemplo aqui, que é o contrato entre as features, que é aquilo que eu estava falando para você, mas eu resolvi dar um exemplo um pouco mais claro para ficar um pouquinho mais fácil de você conseguir entender. Então, olha só. Depois eu leio o texto ali. Eu tenho uma feature, por exemplo, de upload. Tá? Video Upload Feature. O que ela provê? Ela provê o path e os metadados para alguém. Beleza? Eu tenho uma outra feature chamada Background Processing Feature, que ela vai fazer o quê?

**[00:45]** Ela vai consumir o upload, vídeo, file, metadata que essa feature fez. Ok? E com isso, eu tenho a geração do meu grafo da seguinte forma. Eu estou falando que o Processing... has a dependencies on video upload. Em cross-feature de integration test, eu tenho que o upload do vídeo atualmente tem que alcançar a pipeline de processamento. Então, essa que é a ideia importante, porque quando eu tenho duas features, elas se integram, eu tenho como a dependência é gerada e eu tenho como que eu testo essa integração. Então, eu tenho o teste de integração entre features e eu tenho a dependência que eu tenho que estar ciente que essas features se integram.

**[01:35]** Então, é basicamente isso que eu acabei de falar. Dentro da feature video upload, tem um provides que vai retornar o file path. A feature background vai consumir o file path. Isso é exatamente o grafo de dependências. Os testes de integração são criados a partir dos consumes. Pelo fato do processing... do cara que vai processar, nessa fase de processar, vai consumir os dados do video upload e vai entrar como critério de aceitação. E esses critérios podem ser um teste E2E, que é o The Video Uploaded Actually Reaches the Processing Pipeline. Então, esse teste garante o handoff entre duas features. Logo, todo consumidor acaba criando um teste desse tipo. Então, qual que é a regra que eu estou estabelecendo aqui no meu racional?

**[02:24]** que qualquer cara, qualquer feature que consome algo, precisa de um teste garantindo que ela consegue chegar até o destino final. Ok? Então, isso é importante. Então, eu preciso ter esse racional. Se tudo que consome vai criar um teste de integração, isso vai me ajudar... a me dar mais tranquilidade de que as minhas features estão falando. Então, esse tipo de contrato é importante para que a gente tenha esse racional. Então, se eu tivesse que gerar em traços uma regra na sua cabeça agora, seria toda vez que eu quero grudar uma feature na outra, eu vejo qual feature que consome a outra e falo que eu tenho que ter um teste para garantir...

**[03:13]** que essa feature está conseguindo conversar com outra que ela consome, Que é algo óbvio, né? Mas na hora de a gente criar um PRD, um documento, um framework ou qualquer coisa desse tipo, às vezes isso fica para trás e aí que as coisas acabam não se encaixando mais, Tá? Então esse aí é um ponto, tá? E aqui está um exemplo do projeto atual que eu vou mostrar para vocês no próximo vídeo.

---

← [Integração entre features](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a01-integracao-entre-features.md) · [Gerando features em batch com subagentes](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a03-gerando-features-em-batch-com-subagentes.md) →
