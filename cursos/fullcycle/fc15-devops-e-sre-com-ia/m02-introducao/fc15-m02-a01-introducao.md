---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Introdução"
aula: 1
titulo: "Introdução"
duracao: "07:35"
status: transcrita
conteudo_id: 18519
video_id: "99633859-b8ee-463d-9bf1-e44eecb0dbcc"
temas: []
---

# Introdução

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Introdução](fc15-m02-introducao.md)

← [Código-fonte](../m01-material-e-codigo-fonte/fc15-m01-a01-codigo-fonte.md) · [Conceitos, Arquitetura & Hands-on](../m02-introducao/fc15-m02-a02-conceitos-arquitetura-hands-on.md) →

## Transcrição

**[00:00]** Fala pessoal, sejam bem -vindos ao módulo 1. Aqui começa a parte prática. Se vocês ainda não configuraram o ambiente, o Docker, K3D e Python, pausem agora o vídeo e façam a configuração antes de continuar, ok? Nesse módulo, vamos partir de uma aplicação que já tem SLO definido e vamos definir e vamos gerar todo o pacote de plataforma via AI. Dockerfile, Docker Compose para o ambiente de Dev, Manifesto Kubernetes para o ambiente de Prod, o Rambook, que vai explicar como fazer o troubleshoot de toda a aplicação, o DesignDoc, que vai explicar a aplicação em si e vamos construir duas skills reutilizáveis que toda a equipe pode usar no seu dia a dia para fazer algumas coisas específicas da...

**[00:55]** da aplicação e gerar alguns relatórios da aplicação em si, ok? Então, vamos embora lá. Vamos fazer essa prática aí. Então, pessoal, primeira parte aqui, a gente vai falar um pouco das ferramentas que a gente vai usar durante esse módulo, ok? Então, se tratando de LLM e as interfaces para conversação, a gente vai falar do Open Code, tá bom? A gente vai usar durante todo esse módulo o Open Code. E o LLM Studio, se você não tiver nenhuma assinatura de LLM. Algumas outras opções. O OpenCode Go é a opção paga do OpenCode, que você paga 5 dólares e consegue ter acesso a vários modelos top de linha do mercado, modelos open source, que eles liberam isso para você.

**[01:43]** Você pode também usar o CloudCode ou o Copilot, se for. se você tiver ele disponível, ok? No nosso caso aqui, no meu caso, que eu vou mostrar para vocês, eu vou usar o OpenCode Go com alguns modelos como GLM 5 .1, que é um modelo chinês, é um modelo de alta performance que vai ajudar a gente bastante aqui. Na parte de container e orquestração, a gente vai usar o Docker. para fazer o build e o run dos containers que a gente precisa, o build das imagens e o run do container, ok? Vamos gerar docker files, docker composer e fazer o docker build para gerar a imagem, beleza? Para a parte do Kubernetes, a gente vai ter o K3D. O K3D, ele sobe um container...

**[02:32]** cluster Kubernetes usando container Docker dentro da máquina. Então você consegue ter um cluster Kubernetes interno dentro do seu servidor para fazer os seus testes. E a alternativa que vocês podem usar é o EKS ou GKE da Google. EKS da AWS e GKE da Google. E para a validação do código, a gente vai usar o Python 3 .11 mais o código de validação. A gente vai usar o Python 3 .11 mais FastAPI. e o Docker Build com o Dive Code Kubectl ali, para a gente fazer a subida dos serviços em Kubernetes, ok? GitHub Actions é o destaque de CSD, mas a gente vai falar disso um pouco mais no módulo 2, porque são eles que vão fazer o deploy automático para você.

**[03:21]** Nossa regra aqui normalmente é sempre o software open source primeiro. O ferramenta gratuita é sempre o começo. Se necessário, você pode usar, se necessário, se você tiver, você pode usar ferramentas pagas, aí no caso de cada um, combinado? Aqui eu vou dar um destaque para a ferramenta do Open Code, porque ela vai ajudar a gente em vários momentos aqui, e ela executa em um diretório local da sua máquina, do seu computador, né? Então, ela consegue gerar... toda a documentação, todos os artefatos, tudo que for necessário dentro do próprio diretório do seu app que foi desenvolvido. No nosso caso, a gente vai ter um app aqui. Vocês provavelmente vão ter disponível. Então, vocês usam ele como exemplo para fazer as aulas aqui. Então, a ordem do fluxo é os prompts.

**[04:16]** A gente vai usar alguns prompts aqui que já estão pré-definidos. Eu vou passar para vocês também. A gente vai colocar esse prompt no OpenCode. Esse OpenCode vai fazer a geração dos artefatos para a gente. No caso ali, está mostrando que ele vai chamar o LM Studio se você fizer a stack toda local. Se você rodar o modelo da LM local, que vai gerar os artefatos e a gente vai fazer a validação. Essa validação, a gente vai fazer a subida do serviço e vamos rodar ele localmente e vamos rodar ele usando Kubernetes também. Então, o OpenCode vai ser a nossa interface principal. Esse OpenCode, eu estou usando o OpenCode Go, que eu já falei, que é para a gente ter acesso a modelos de maneira mais fácil. Mas fique ao seu critério usar ele ou qualquer outro software de desenvolvimento que você use com AI. Combinado?

**[05:09]** Agora, a gente vai alinhar um pouco aqui os conceitos do DevOps moderno de 2026, tá? Então, o DevOps moderno de 2026 não é só CICD, ele é um ecossistema completo. Então, ele envolve muita coisa do que uma esteira de CI/CD. Então, ele tem o DORA 2025, que são as métricas de Deploy Frequency, Lead Time, Change Failure, Rate e MTTR, que eu já falei um pouco lá no módulo 0. Beleza? Então, a gente precisa do DORA 2025 para ter mais velocidade e governança na nossa stack de Deploy. Ok, falamos um pouco do DORA 2025 e agora o segundo ali é o GitOps, que sendo o Git como a fonte da verdade de tudo. Ou seja, o estado desejado da sua infraestrutura é um arquivo YAML que está dentro do Git.

**[06:07]** E um orquestrador como Argo CD ou Flux CD faz a sincronização automática desses arquivos YAML, que é o estado do seu cluster, para dentro dele, para dentro do cluster. Faz o deploy para você, usando pipelines de CI/CD, etc. E usando as branch master ou main, dependendo do Git que você estiver usando, para fazer a sincronização. Combinado? A Platform Engineering, em vez de cada time reinventar a roda, criamos Golden Paths. Templates e plataformas internas que reduzem a carga cognitiva do desenvolvedor. O desenvolvedor pede, quer um serviço com banco de dados. A plataforma provisiona tudo. Ou seja, você consegue criar coisas padronizadas de acordo com a estrutura da plataforma.

**[06:54]** A plataforma vai servir todo mundo ali. O ponto é, DevOps é uma cultura e método. Então a gente tem que colocar essa cultura para dentro das empresas. É o método certo de fazer as coisas. Platform Engineer é o produto interno, que é o que entrega o DevOps. O SRE é a engenharia de confiabilidade, onde a GNI atua em todos os três. A GNI pode ajudar em todas as três partes principais da infraestrutura, como o código, que seria a parte de... DevOps, a parte de plataforma de linha e a parte de SRE, ok?

---

← [Código-fonte](../m01-material-e-codigo-fonte/fc15-m01-a01-codigo-fonte.md) · [Conceitos, Arquitetura & Hands-on](../m02-introducao/fc15-m02-a02-conceitos-arquitetura-hands-on.md) →
