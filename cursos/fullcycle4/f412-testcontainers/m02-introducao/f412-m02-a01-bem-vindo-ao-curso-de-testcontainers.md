---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testcontainers"
modulo: "Introdução"
aula: 1
titulo: "Bem-vindo ao curso de Testcontainers"
duracao: "04:34"
status: transcrita
conteudo_id: 16945
video_id: "efd14420-6556-4317-b519-ee244f4db448"
temas: []
---

# Bem-vindo ao curso de Testcontainers

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testcontainers](../f412-testcontainers.md) › [Introdução](f412-m02-introducao.md)

← [Código fonte](../m01-material-e-codigo-fonte/f412-m01-a01-codigo-fonte.md) · [Fundamentos do Testcontainers](../m02-introducao/f412-m02-a02-fundamentos-do-testcontainers.md) →

## Transcrição

**[00:00]** Salve dez, beleza? Seja bem-vindo ao curso de teste containers. Meu nome é Luiz Carlos, sou CTO e professor na FullCycle. TestContainers é uma das ferramentas que mais revolucionou a forma como escrevemos testes de integração nos últimos anos. Se você já passou por aquela frustração de ter testes quebrando por causa de ambientes compartilhados, database mal configurados, ou aquele famoso, na minha máquina funciona, você vai adorar o que vamos aprender aqui. A ideia do TestContainers é simples, mas poderosa. usar containers para criar ambientes de testes isolados, consistentes e próximos da realidade de produção. Sem mocks complexos, sem ambientes compartilhados entre desenvolvedores e, principalmente, com a garantia de que seus testes sempre começam com o ambiente limpo e conhecido. Neste curso, o nosso foco é dominar testes de containers de uma forma profissional.

**[01:06]** Nós vamos usar Node.js e TypeScript nos exemplos práticos, mas os conceitos que você vai aprender aqui pode ser aplicado com qualquer linguagem que tenha suporte ao teste containers, como Java, Golang, Python, .NET, PHP e outras. Vamos explorar desde os fundamentos até as técnicas avançadas de otimização e reuso de containers, além de aprender a usar o teste containers não só para testes, mas para o ambiente de desenvolvimento também. Aqui estão os principais tópicos que vamos abordar ao longo do curso. Na introdução, vamos entender os fundamentos do teste containers, como ele funciona, quando usar e como preparar-se o ambiente de desenvolvimento.

**[02:00]** Nos primeiros passos, criaremos nosso primeiro container de teste, aprenderemos sobre o Hiuk, o limpador automático de recursos, trabalharemos com porta e exposição de serviços e dominaremos o Wait Strategies, para garantir que os containers estejam prontos antes dos testes. Em módulos e integrações, exploraremos os módulos específicos do Test Containers para tecnologias populares, como PostgreSQL, LocalStack para testar serviços da AWS, e o PlayWrite da Microsoft para testes end-to-end. E ainda veremos o AirMock para mock de APIs HTTP. Em gerenciamento avançado, aprenderemos a trabalhar com variáveis de ambiente, configurar redes entre containers e gerenciar volumes e persistência de dados, além de técnicas avançadas de configuração.

**[03:00]** Em Docker Compose, veremos como usar o Docker Compose com testcontainers para criar ambientes de teste complexos com múltiplos serviços interdependentes, além de explorar profiles e configurações avançadas. Em otimização e reuso, descobriremos técnicas para reutilizar containers entre testes, melhorar a performance com cache de imagens, executar testes em paralelo, gerenciando múltiplos containers de uma mesma ferramenta simultaneamente. Em cenários avançados, aprenderemos a usar test containers dentro de containers Docker em Docker ou Docker Dind, a trabalhar com Docker remoto, customizar imagens para testes e explorar casos de uso avançados como ambiente de desenvolvimento.

**[03:57]** Em CI e CD e produtividade, veremos como estruturar testes de forma eficiente, implementar estratégias de debugging e troubleshooting, configurar test containers em pipelines de CI e CD e aplicar boas práticas para garantir testes confiáveis e performáticos. Muito legal, não é? Bora pra mais uma saga aqui na Full Cycle. Eu espero que você curta bastante esse curso e aprenda muito sobre teste com o Thames. Vamos começar a nossa trilha.

---

← [Código fonte](../m01-material-e-codigo-fonte/f412-m01-a01-codigo-fonte.md) · [Fundamentos do Testcontainers](../m02-introducao/f412-m02-a02-fundamentos-do-testcontainers.md) →
