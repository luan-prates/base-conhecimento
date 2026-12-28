---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Balanceamento de carga"
aula: 8
titulo: "Hands-on de tipos de balanceadores Pt.1"
duracao: "02:01"
status: transcrita
conteudo_id: 16243
video_id: "25ab041f-b220-4465-b30a-8a9a17f272fe"
temas: []
---

# Hands-on de tipos de balanceadores Pt.1

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Balanceamento de carga](f408-m03-balanceamento-de-carga.md)

← [Tipos de balanceadores](../m03-balanceamento-de-carga/f408-m03-a07-tipos-de-balanceadores.md) · [Hands-on de tipos de balanceadores Pt.2](../m03-balanceamento-de-carga/f408-m03-a09-hands-on-de-tipos-de-balanceadores-pt-2.md) →

## Transcrição

**[00:00]** Nessa segunda demonstração, iremos observar o comportamento de um balanceador de carga, que vai estar trabalhando no modo round-robin, mas a gente vai fazer algumas configurações de roteamento, utilizando regras com base no host, path e definição de uma rota de fallback. A topologia da infraestrutura não é muito diferente da anterior Então a gente vai estar utilizando mais ou menos as mesmas definições de workloads A mesma topologia de infraestrutura A diferença é que a gente vai fazer uma exposição ali de um application load balancer Que tem a regra de roteamento com base nesse host, que é apilaboratório.com.br, passando para uma rota bar users, que vai direcionar para o Node 2, e um laboratório.com.br, qualquer path que vai redirecionar ali para o Node 1.

**[01:02]** E para as rotas desconhecidas, a gente vai fazer com que esse load balancer ele responda como not found, com status code 404. Seguindo aqui, então eu deixei aqui no readme a configuração ali do passo a passo. Então, também vocês vão ter acesso ao script de CloudFormation, mas vamos fazer aqui o provisionamento inicial, então seguindo aqui o roteiro, então vou fazer o provisionamento do segundo script de construção do ambiente, onde a gente vai colocar para provisionar, Está ok. Já criou o stack. Vou vir aqui no CloudFormation e ele está aqui em criação.

**[01:54]** Assim que eu terminar de provisionar, eu volto aqui para a gente poder continuar.

---

← [Tipos de balanceadores](../m03-balanceamento-de-carga/f408-m03-a07-tipos-de-balanceadores.md) · [Hands-on de tipos de balanceadores Pt.2](../m03-balanceamento-de-carga/f408-m03-a09-hands-on-de-tipos-de-balanceadores-pt-2.md) →
