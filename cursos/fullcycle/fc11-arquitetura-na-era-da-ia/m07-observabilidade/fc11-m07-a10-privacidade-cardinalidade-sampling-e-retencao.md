---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Observabilidade"
aula: 10
titulo: "Privacidade, cardinalidade, sampling e retenção"
duracao: "06:28"
status: transcrita
conteudo_id: 18757
video_id: "51268e70-6706-4243-a932-f1414c5fb6f3"
temas: []
---

# Privacidade, cardinalidade, sampling e retenção

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Observabilidade](fc11-m07-observabilidade.md)

← [Código e Docker Compose](../m07-observabilidade/fc11-m07-a09-codigo-e-docker-compose.md) · [Controlando captura de conteúdo por ambiente](../m07-observabilidade/fc11-m07-a11-controlando-captura-de-conteudo-por-ambiente.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente viu como enviar traces para ferramentas diferentes usando o OpenTelemetry como base. O ponto principal foi separar a instrumentação do destino. A aplicação gera a telemetria com o padrão aberto e depois essa telemetria pode ir para um LangFuse, um Jaeger ou qualquer outro backend compatível. Agora a gente precisa falar sobre um cuidado que é tão importante quanto instrumentar. que é decidir o que não deve ser enviado. Esse é um ponto ali fundamental em aplicações com IA, porque a telemetria pode carregar muito mais informação do que parece. Em uma aplicação tradicional, um log mal feito já pode vazar dados sensíveis.

**[00:48]** Numa aplicação com IA, esse risco aumenta, porque o prompt pode conter dados do usuário. Um contexto de reg pode conter documentos internos. O retorno de uma ferramenta, por exemplo, pode trazer informações mega privadas. E a resposta do modelo pode conter dados que não deveriam ficar disponíveis numa ferramenta de observabilidade. Então, a primeira regra é simples. Observabilidade não significa capturar tudo. A gente quer conseguir investigar o sistema, mas sem transformar a ferramenta de observabilidade numa cópia paralela dos dados sensíveis da aplicação. No nosso projeto, por exemplo, a instrumentação registra informações como request ID, feature, tenant, produto, tempos, contagens, filtros, uso de tokens e modelo.

**[01:43]** Isso é útil para investigar o comportamento do pipeline. Mas a gente evita enviar... Pergunta completa, prompt completo, chunks completos, documentos completos e a resposta completa, incluindo o API Key ou a URL do banco. Essa separação é intencional. O que a gente quer mandar para a observabilidade são sinais seguros. Contagens, flags, nomes de etapas, tempo de execução, modelo usado, quantidade de tokens, quantidade de chunks, e se a gente realmente teve resposta, ou se a gente teve um recurso na resposta, ou se a gente teve um erro, por exemplo. O que a gente não quer mandar sem uma decisão explícita é conteúdo bruto.

**[02:32]** Então, isso nos leva a outro conceito importante, que é a cardinalidade. Cardinalidade, nesse contexto, é a quantidade de valores diferentes que um atributo pode ter. Por exemplo, feature é igual a regchat. Ela tem baixa cardinalidade, porque provavelmente existem poucas features. Model, por exemplo, GPT-4.1 mini, também tende a ter baixa cardinalidade. Agora, se você coloca a pergunta inteira do usuário como um atributo de span, cada pergunta pode ser um valor diferente no final das contas. Então isso explode essa cardinalidade. A alta cardinalidade dificulta consultas, aumenta o custo, polui bastante os dashboards e pode prejudicar.

**[03:23]** O back-end de fazer realmente a observabilidade. Além disso, no caso de A, atributos de alta cardinalidade frequentemente carregam dados sensíveis. Uma pergunta do usuário, e-mail, nome, o prompt completo, resposta completa, conteúdo do chunk, e tudo isso pode gerar ali problema. Então, uma boa prática é usar atributos estáveis e controlados. Em vez de registrar a pergunta inteira, registre o tamanho da pergunta ou um hash, se fizer sentido, por exemplo. Em vez de registrar o chunk inteiro, registre o chunk ID. O arquivo de origem... E, por exemplo, a quantidade de chunks, você também, nesses casos, você pode registrar. Em vez de registrar um prompt completo, você pode fazer o quê?

**[04:13]** Registre a versão do prompt. Então, em vez de registrar uma resposta inteira, registre se teve resposta ou se ela foi recusada e quantos tokens foram gerados. E agora, a gente entra num outro ponto, que é o de sampling. Eu tinha comentado isso. Então, sampling é decidir... Quais execuções serão armazenadas ou exportadas? Em desenvolvimento, talvez faça sentido capturar quase tudo. Em produção, já talvez não. Você pode capturar uma porcentagem dessas requisições normais, mas guardar 100% dos erros pode guardar todas as respostas sem fonte, todas as chamadas caras, todos os timeouts ou todas as execuções que passaram de um limite de latência.

**[04:58]** Então, isso é uma decisão. Arquitetural, você não precisa tratar todas as requisições da mesma forma. Uma execução bem-sucedida, barata e rápida, talvez não precise ser guardada com o mesmo nível de detalhe que uma execução lenta, cara ou com erro. E por último, a gente tem a retenção. Retenção é por quanto tempo esses dados vão ficar armazenados. Traces, logs e eventos não deveriam ficar guardados para sempre, ali sem nenhum critério. Quanto mais sensível o sistema, mais importante é definir o período de retenção, controle de acesso e a política de limpeza. Ambientes diferentes também podem ter políticas completamente diferentes. Em desenvolvimento, talvez o time aceite mais detalhes para fazer um debug ali.

**[05:49]** Em staging, a gente já começa a se aproximar de produção. Em produção, a política precisa ser muito mais restrita. Menos conteúdo bruto, menos exposição, mais controle de acesso e mais cuidado com a retenção. Então, a ideia principal dessa aula é uma boa arquitetura de observabilidade não define apenas o que a gente vai capturar. Ela define o que não capturar, quando capturar... por quanto tempo a gente tem que guardar e quem vai poder acessar. Então já no próximo vídeo a gente já vai levar um pouquinho isso mais pra prática. Vamos nessa!

---

← [Código e Docker Compose](../m07-observabilidade/fc11-m07-a09-codigo-e-docker-compose.md) · [Controlando captura de conteúdo por ambiente](../m07-observabilidade/fc11-m07-a11-controlando-captura-de-conteudo-por-ambiente.md) →
