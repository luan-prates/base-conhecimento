---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Introdução à arquitetura multitenant"
aula: 6
titulo: "Agenda"
duracao: "06:05"
status: transcrita
conteudo_id: 16307
video_id: "f65c3685-263b-4cca-93e5-fbb5b734cf48"
temas: []
---

# Agenda

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Introdução à arquitetura multitenant](f416-m02-introducao-a-arquitetura-multitenant.md)

← [Vantagens e desvantagens](../m02-introducao-a-arquitetura-multitenant/f416-m02-a05-vantagens-e-desvantagens.md) · [Visão geral dos modelos](../m03-modelos-de-arquitetura-multitenant/f416-m03-a01-visao-geral-dos-modelos.md) →

## Transcrição

**[00:00]** Olá pessoal, parabéns por chegar ao final do nosso primeiro módulo. Você agora tem uma base sólida sobre o que é Multitenancy, sua história, seus exemplos e os principais trade-offs. Para coroar este módulo introdutório, vamos primeiro fazer uma rápida revisão do que aprendemos e depois apresentarei a você a jornada completa que faremos junto neste curso. Neste primeiro módulo, cobrimos alicerces da arquitetura multitenant. Começamos desmitificando o que é multitenancy, usando a analogia do prédio de apartamentos para ilustrar como múltiplos clientes compartilham uma única instância de software, mantendo seus dados logicamente isolados. única instância de software, mantendo seus dados logicamente isolados. Em seguida, exploramos de onde surgiu o multi-tenancy, traçando sua evolução desde a era do software on-premises até a ascensão do SaaS e da computação em nuvem, que tornaram essa arquitetura tão viável e desejável devido a sua economia de escala e agilidade. Concretizamos o conceito com exemplos do mundo real, vendo como gigantes como a Google, Slack, Pipefy, Conta Azul, até mesmo versões SaaS do SAP e Hubspot utilizam Multitenancy como espia dorsal de seus serviços. Aprofundamos na diferença crucial entre multi-tenant e multi-instance, entendendo que, enquanto multi-tenant compartilha recursos para eficiência, multi-instance oferece isolamento físico dedicado por cliente, cada um com suas próprias vantagens e desvantagens de custo e complexidade.

**[01:42]** e desvantagens de custo e complexidade. E por fim, analisamos as vantagens e desvantagens específicas da Multitenancy, ponderando os benefícios da eficiência de recursos, manutenção simplificada e escalabilidade, contra os desafios de maior complexidade de design, preocupações como segurança, o efeito do vizinho barulhento e customização limitada. Com essa base sólida, você está pronto para mergulhar nos detalhes de como construir e gerenciar sistemas multi-tenancy. Agora, vamos ver uma visão geral do que é o curso e a sua jornada daqui para frente. Este curso foi cuidadosamente desenhado para levar você do entendimento conceitual à implementação prática de soluções multitenant.

**[02:29]** Abordaremos desafios mais comuns e as melhores práticas, sempre com foco em exemplos modernos e aplicáveis. Tudo bem? Vamos lá ver essa jornada? Tem aqui um mini gráfico do como seria essa jornada. Estamos saindo do módulo 1 para entrar no módulo 2, que será o nosso próximo módulo. Vamos mergulhar nos diferentes modelos de arquitetura multitenant. Lá você vai ver como o modelo single tenant de forma comparativa e veremos também o shared database, isol Isolated Schema e Shared Database Shared Schema. Vamos entender as implicações de cada um e quando aplicar cada modelo com exemplos práticos. No módulo 3, Design e Modelagem de Dados Multitenant, a modelagem de dados é um pilar fundamental em Multitenancy.

**[03:21]** Neste módulo, você aprenderá a modelar entidades de forma eficiente e segura com foco em banco de dados relacionais Postgres e NoSQL com MongoDB. Abordaremos indexação, particionamento e estratégias avançadas de modelagem para otimizar a performance. No módulo 4, Segurança e Isolamento, a segurança e o isolamento dos dados são cruciais em ambientes multi-tenant. Exploraremos princípios de segurança, como implementar row-level security, para garantir que um tenant só acesse seus próprios dados. E discutiremos a segurança na camada de aplicação, caches e mensagens. No módulo 5, Deploy, Roteamento e Observabilidade, como entregar e gerenciar uma aplicação multi-tenant. Este módulo cobre deploy dinâmico, features flags por tenant e como rotear requisições corretamente. Também abordaremos a observabilidade com OpenTelemetry, dashboards segmentados e como coletar logs e métricas isoladamente por tenant.

**[04:28]** No módulo 6, chamado de Escalabilidade, Microserviços e Design de Software Multitenancy, discutiremos padrões de tenant routing, como a multitenancy se aplica em arquitetura de microserviços, gerenciamento de conteúdo, tracing e princípios de design orientado a domínio para sistemas multi-tenancy. No módulo 7, design e operações avançadas, vamos aprofundar em design e partners específicos para multi-tenancy, boas práticas de testes, gerenciamento de ciclos de vida de tenants, versionamento, compatibilidade e até como monitorar o custo por tenant. Veremos também princípios da clear territory e API seguras. E finalmente, no nosso módulo 8, que é projeto final, vamos fechar ele com chave de ouro. O último módulo será totalmente prático. Você aplicará todo o conhecimento adquirido em um projeto final, onde vamos arquitetar uma solução multitenante do zero, desde o entendimento de requisitos e a escolha do modelo até a implementação dos serviços, segurança, testes, observabilidade e documentação.

**[05:39]** Pessoal, chegamos ao fim do nosso módulo 1. Parabéns por sua dedicação. Você agora tem uma base sólida para embarcar nessa jornada profunda e prática e aí, preparado para o próximo módulo? no módulo 2 vamos desvendar os modelos da arquitetura multitenant e entender as decisões fundamentais por trás de cada um clique na próxima aula para continuar sua evolução, te vejo lá

---

← [Vantagens e desvantagens](../m02-introducao-a-arquitetura-multitenant/f416-m02-a05-vantagens-e-desvantagens.md) · [Visão geral dos modelos](../m03-modelos-de-arquitetura-multitenant/f416-m03-a01-visao-geral-dos-modelos.md) →
