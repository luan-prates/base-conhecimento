---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 1
titulo: "Introdução"
duracao: "06:12"
status: transcrita
conteudo_id: 852
video_id: "392c32b1-3c85-4c04-b0af-6330780d1b3c"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [Considerações](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a11-consideracoes.md) · [Security Context - Introdução](../m17-seguranca/dp06-m17-a02-security-context-introducao.md) →

## Transcrição

**[00:00]** Fala aí, beleza? Seja bem-vindo, seja bem-vinda a mais um capítulo aqui do nosso curso de Docker. E nesse capítulo a gente vai falar sobre um ponto de extrema importância quando a gente quer colocar aplicações escaláveis de grande porte no ar. Nós vamos falar sobre segurança, porque por muitos anos, principalmente ali na época da pandemia, a gente se preocupou muito em desenvolver aplicações, colocar aplicação no ar, no ambiente de cloud, no Kubernetes, e pouco se pensou em segurança. E hoje, você trabalhar com segurança no seu ambiente cloud native vai fazer você se diferenciar no mercado, porque hoje no mercado muitos profissionais estão sendo procurados para implementar essas práticas de segurança que foram ignoradas antes e que hoje custam milhares ou até milhões de reais para as empresas, no caso de empresas fora em dólar. Mas enfim, trazendo vários prejuízos para as empresas e também colocando a confiabilidade das aplicações, dos produtos e das empresas em risco.

**[01:05]** Então, hoje, segurança é algo fundamental. E quando a gente fala em segurança, em ambiente cloud native, nós temos quatro camadas de segurança, quatro camadas que nós podemos implementar segurança na nossa solução, que também nós chamamos dos quatro Cs. O primeiro C, ele é o C de cloud. Quando a gente fala aqui cloud, pode ser a cloud pública, AWS, Azure, Google, por aí vai, ou também a sua cloud privada, o seu data center. Por isso que eu coloquei aqui cloud barra data center. E o que está relacionado aqui nesse primeiro C, nessa camada de segurança? São as práticas que vão garantir a segurança no acesso aos recursos de cloud ou do seu data center. Então, em relação à segurança do hardware, onde essas aplicações são executadas, onde é executada essa solução, quando a gente fala em cloud pública, quando a gente fala em AWS, quando a gente fala em Azure, essa parte de hardware passa a não ser uma preocupação nossa.

**[02:12]** Mas quando tem data center, sim, você tem que se preocupar com data center. E quando a gente fala também em cloud pública, não é simplesmente achar que toda parte de segurança é responsabilidade do cloud provider essa segurança ela é compartilhada porque por mais que a WS, Azure, Google tenham ali o controle sobre a segurança do hardware você pode dar acesso a pessoas que não tenham permissão para gerenciar e criar os seus recursos em ambiente de nuvem. Pode deixar uma senha exposta, não utilizar dois fatores de autenticação e por aí vai. Então, a segurança no ambiente de cloud, seja ele público, como os cloud providers, é compartilhada junto com quem trabalha ali, com quem fornece isso para você.

**[03:05]** Quando a gente fala em data center, a responsabilidade é ainda maior, porque normalmente você vai gerenciar o hardware também. A segunda camada, o segundo C, vem do cluster, que é a segurança em cima do Kubernetes. O que eu tenho que fazer no meu Kubernetes para garantir segurança para executar as minhas aplicações isso você vai ver nesse capítulo a gente vai ver aqui as principais práticas é claro que quando a gente fala no ambiente gerenciado como um aks um eks gks da vida você vai ter muito menos trabalho porque essa segurança também é compartilhada com o Cloud Provider. Se você gerencia o Cluster Kubernetes sozinho, você criou ali no braço, na munheca, esse Cluster Kubernetes, você vai ter muito mais responsabilidade. As práticas de segurança que são específicas para o ambiente em que você cria o ambiente Kubernetes, você vai ver com mais detalhes no Kubernetes Administração.

**[04:07]** Aqui a gente vai falar mais a nível de plataforma Kubernetes e também a nível de aplicação, beleza? Depois, nós temos aqui o terceiro C, que é o Container. O que você pode fazer a nível de construção do seu container, a construção da sua imagem para garantir segurança. Tudo isso você vê no curso de Docker, onde tem também lá um capítulo específico sobre segurança relacionada a Docker, inclusive mostrando ferramentas que te ajudam a garantir essa segurança. Então se você ainda não sabe como aplicar segurança em contêineres volta lá no capítulo de segurança no doc que você vai entender melhor certo e o quarto c aqui é o nível de código que eu posso fazer a nível de código para garantir segurança na minha aplicação e aí vem as boas práticas de desenvolvimento quando você trabalha comimento. Quando você trabalha com SQL Injection, quando você trabalha com boas práticas de desenvolvimento, aplicações de boas práticas também de parametrização do seu código, não colocar chaves hardcode no seu código, não deixar nenhuma credencial exposta, connection string, por aí vai.

**[05:23]** Então, esses são os 4 e 6 de segurança cloud native. A cloud, o cluster, o container e o código. É claro que tem também em inglês que é cloud, cluster, container and code. Essas são as quatro práticas. E aqui, como eu disse, a gente vai focar no que está relacionado a cluster kubernetes o que que você pode fazer no seu cluster kubernetes para garantir as boas práticas de segurança então aqui a gente vai ver tópicos como security context, network policy, service account, RBAC e por aí vai eu vou mostrar aqui outras coisinhas a mais tá tudo relacionado à segurança vai estar aqui nesse capítulo. Certo? Então, vamos lá entender mais sobre segurança no ambiente Kubernetes.

---

← [Considerações](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a11-consideracoes.md) · [Security Context - Introdução](../m17-seguranca/dp06-m17-a02-security-context-introducao.md) →
