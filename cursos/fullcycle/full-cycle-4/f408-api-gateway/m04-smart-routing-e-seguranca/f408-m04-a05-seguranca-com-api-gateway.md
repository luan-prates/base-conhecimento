---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Smart Routing e segurança"
aula: 5
titulo: "Segurança com API Gateway"
duracao: "04:02"
status: transcrita
conteudo_id: 16250
video_id: "15d934f3-691f-4b86-b061-e2a293071ca1"
temas: []
---

# Segurança com API Gateway

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Smart Routing e segurança](f408-m04-smart-routing-e-seguranca.md)

← [Introdução a segurança](../m04-smart-routing-e-seguranca/f408-m04-a04-introducao-a-seguranca.md) · [Zero trust](../m04-smart-routing-e-seguranca/f408-m04-a06-zero-trust.md) →

## Transcrição

**[00:00]** Quando falamos de arquiteturas modernas, estamos falando de arquiteturas cujos seus estruturais são de microserviços, ou seja, arquiteturas distribuídas. E a gente observa uma crescente demanda e oferta de soluções SaaS e micro SaaS, onde todas essas aplicações, seja para integrar com esses produtos, ou seja, para integrar dentro do nosso próprio ecossistema, o nosso próprio parque tecnológico, uma crescente demanda de integrabilidade através do uso de APIs. E principalmente quando a gente vai para um produto SaaS e micro SaaS, ou às vezes a gente está fazendo uma integração com um parceiro, com aplicações terceiras, a gente vai fazer isso por meio de internet e as APIs elas estão expostas para o mundo, o que significa que elas estão cada vez mais sujeitas aos ataques mais comuns que é a injeção de código, autenticação e autorização de maneira indevida, podemos fazer design de APIs que acabam gerando até uma exposição excessiva de dados.

**[01:09]** Podemos ser alvos de ataques de força bruta e assim por diante. E pelo fato de ser uma arquitetura distribuída, ou seja, a gente tem N aplicações ali, uma requisição que a gente recebe passa por N aplicações ali, uma requisição que a gente recebe, ela passa por N aplicações. Então, isso acaba sendo um requisito mandatório, a gente tem um controle de acesso mais granular para dizer o que aquela credencial de fato tem acesso, passa a ser mandatório a gente poder fazer uma validação contínua daquela identidade, de forma que ela não seja tão estática, ter visibilidade de ponta a ponta do que aquela credencial está acessando dentro do nosso ecossistema. E aí, para isso, a gente precisa se basear em modelos de autenticação fortes e análise de contexto.

**[01:59]** E análise de contexto é basicamente fluxo de autorização. E a segurança de APIs gates, ela se torna também, acho que mais críticas, principalmente para as empresas que precisam estar em conformidade com alguma regulação. LGBT é uma regulação bem comum entre todas as empresas, acho que todas têm que acabar cumprindo esse tipo de regulação, mas a gente tem outras que são bem rígidas, como a PCA e DSS, por exemplo, que é para contextos talvez que envolvem uso de cartão de crédito, e não é raro hoje em dia a gente falar que empresas estão sofrendo com vazamento de dados, seja porque alguém conseguiu adentrar alguma camada produtiva ou é uma API que está mal protegida e que levou a esse tipo de cenário, né, e esse tipo de cenário acarreta multas para as empresas que a gente trabalha, acarretam talvez algo que é até pior, né, que são danos à reputação empresas que a gente trabalha, acarretam talvez algo que é até pior, que são danos à reputação, que são difíceis de recuperar ao longo do tempo.

**[03:10]** E hoje nas nossas arquiteturas é bem comum que a gente tenha como componente de solução ali na borda que é o API Gateway, que ele vai acabar centralizando todo o tráfego de entrada e talvez seja, na verdade, o melhor ponto que a gente tem para poder colocar camadas de proteção de segurança. Então, é onde a gente vai colocar mecanismos de autenticação, mecanismos de autorização, configurar um rate limit para amenizar ataques de DDoS, ativar trilhas de auditoria, rastreamento. Então, hoje em dia, da forma como as empresas se integram, segurança em APIs não é algo opcional.

---

← [Introdução a segurança](../m04-smart-routing-e-seguranca/f408-m04-a04-introducao-a-seguranca.md) · [Zero trust](../m04-smart-routing-e-seguranca/f408-m04-a06-zero-trust.md) →
