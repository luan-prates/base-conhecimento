---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "Comunicação e resiliência"
aula: 8
titulo: "Próximo passo"
duracao: "01:35"
status: transcrita
conteudo_id: 15399
video_id: "f1d5cfd6-169b-4584-b1d4-7568b19b0fb5"
temas: []
---

# Próximo passo

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [Comunicação e resiliência](fc02-m04-comunicacao-e-resiliencia.md)

← [Protobuf VS Flatbuffers](../m04-comunicacao-e-resiliencia/fc02-m04-a07-protobuf-vs-flatbuffers.md) · [DevOps e SRE](../m05-devops-e-sre/fc02-m05-a01-devops-e-sre.md) →

## Resumo da plataforma

### Exemplo mínimo de comunicação com gRPC
Retomando a interface síncrona eficiente entre backends já discutida anteriormente, o próximo passo é fazer a comunicação realmente funcionar entre um client e um server. O exercício mínimo consiste em definir um contrato, gerar os artefatos da linguagem escolhida, implementar um servidor com um método simples e criar um cliente que invoque esse método. Esse fluxo transforma o conceito em observação concreta: contrato, chamada remota, resposta e validação do comportamento. Se a implementação falhar, o ponto de inspeção costuma estar na compatibilidade entre o arquivo de definição, o código gerado e a porta exposta pelo servidor.

### O que observar ao implementar o gRPC
A utilidade do exercício não está em produzir um sistema completo, mas em enxergar as peças obrigatórias e a ordem correta de montagem. O contrato define a operação e as mensagens; o servidor materializa a regra; o cliente consome a operação como se fosse uma chamada local, embora exista transporte de rede por trás. Vale testar com payload pequeno e resposta simples para isolar problemas de configuração antes de adicionar autenticação, streaming ou múltiplos serviços. Uma alternativa inicial seria usar REST para validar conectividade, mas aqui o objetivo é exercitar especificamente o fluxo orientado a gRPC.

### Leitura simples de FlatBuffers
Retomando o formato binário já apresentado, o exercício agora é ler um FlatBuffer de forma mínima e observável. Em vez de discutir novamente o contraste com Protobuf, o foco passa a ser carregar um buffer válido e acessar campos específicos por meio da API gerada para o schema. Isso permite perceber, na prática, que a leitura não exige reconstruir todo o objeto em memória para consultar um atributo. O cuidado principal está em usar exatamente o schema compatível com o buffer produzido, porque qualquer divergência compromete a navegação pelos offsets.

### O que validar no experimento com FlatBuffers
Uma implementação simples já basta para revelar as nuances da ferramenta: criar ou obter um buffer, abrir a estrutura raiz e ler alguns campos pontuais. O ganho pedagógico aparece quando você compara o esforço mental da navegação estruturada com a eficiência do acesso direto, entendendo por que FlatBuffers não costuma ser a escolha padrão para integrações comuns. Se a leitura retornar valores incorretos, os primeiros suspeitos são ordem de construção do buffer, schema desatualizado ou acesso ao tipo raiz errado. A alternativa mais simples para integração cotidiana continua sendo o uso de formatos com ergonomia maior, mas esse experimento mostra onde FlatBuffers se justifica.

### Levantamento de características de Kafka e RabbitMQ
A comparação entre Kafka e RabbitMQ fica mais útil quando sai da lógica rasa de vantagens e desvantagens e passa para o funcionamento. Kafka, conforme referenciado anteriormente, organiza a comunicação em torno de tópicos e consumidores interessados; RabbitMQ organiza o fluxo em torno de exchanges, regras de roteamento e filas de destino. A diferença prática aparece no modo como a mensagem circula, em como os consumidores se conectam ao fluxo e em que tipo de problema cada ferramenta torna mais natural resolver. O objetivo do levantamento é identificar nuances operacionais e estruturais, não declarar uma vencedora universal.

### Como comparar sem reduzir a decisão a checklist
Uma comparação útil observa forma de trabalho, modelo mental e efeito arquitetural. Pergunte como a mensagem entra, por onde ela passa, como chega ao consumidor e que tipo de acoplamento lógico o produtor mantém com o restante da solução. Esse tipo de análise prepara decisões melhores do que uma lista genérica de “prós e contras”, porque evidencia compatibilidade com o problema real. O resultado esperado é um entendimento aplicado: quando o fluxo pede difusão orientada a tópico e quando pede roteamento explícito para filas.

## Transcrição

**[00:00]** Bom, pessoal, agora, para que você chegue cada vez com um nível de consciência maior no nosso evento, eu gostaria muito que você fizesse a seguinte tarefa nesse momento. Eu gostaria muito que você conseguisse fazer, independente da linguagem de programação, um exemplo de comunicação utilizando gRPC. Também gostaria muito que você fizesse um exemplo de leitura de um flat buffer. E, por último, eu gostaria que você levantasse a... não digo prós e contras, Por último, eu gostaria que você levantasse, não digo prós e contras, tá? Mas levantassem características do Apache Kafka e do RabbitMQ, tá?

**[00:57]** Não precisa necessariamente ser vantagem ou desvantagem. O que eu quero que você entenda é quais são as nuances e o formato, a forma de trabalho, o funcionamento entre esses dois caras. Então, vamos lá. Kafka versus RabbitMQ, GRPC para fazer uma comunicação entre um client e server, e também uma simples implementação para você brincar com FlatBuffers. Traga isso para o nosso evento, tá bom? Então, conto aí com que você esteja cada vez mais preparado para a gente conseguir avançar nesses dias. Um abraço aí para vocês.

---

← [Protobuf VS Flatbuffers](../m04-comunicacao-e-resiliencia/fc02-m04-a07-protobuf-vs-flatbuffers.md) · [DevOps e SRE](../m05-devops-e-sre/fc02-m05-a01-devops-e-sre.md) →
