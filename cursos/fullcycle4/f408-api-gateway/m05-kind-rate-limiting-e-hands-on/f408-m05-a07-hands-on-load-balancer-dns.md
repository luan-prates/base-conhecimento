---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Kind, Rate limiting e Hands-on"
aula: 7
titulo: "Hands on - Load balancer DNS"
duracao: "01:45"
status: transcrita
conteudo_id: 16262
video_id: "8c312a60-9f01-4561-a95f-f97e412199ea"
temas: []
---

# Hands on - Load balancer DNS

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Kind, Rate limiting e Hands-on](f408-m05-kind-rate-limiting-e-hands-on.md)

← [Hands on - Simulação Kong loadbalancer](../m05-kind-rate-limiting-e-hands-on/f408-m05-a06-hands-on-simulacao-kong-loadbalancer.md) · [Rate Limit](../m05-kind-rate-limiting-e-hands-on/f408-m05-a08-rate-limit.md) →

## Transcrição

**[00:00]** Agora que o network load balancer está criado, a gente pode continuar na sequência para terminar a configuração. Então, aqui o próximo passo seria a gente pegar a informação de qual é o RN do nosso load balancer e com base na RN a gente encontrar qual é o DNS. Então, eu vou pegar aqui esse comando para a gente poder pesquisar os load balancers e encontrar o ARN. Ótimo, já exportou. E aí com base na RN a gente consegue pegar qual é o DNS.

**[00:52]** E aqui já está exportado numa variável o DNS do nosso network load balancer. Ponto importante, quando chegarmos ao final da demonstração, depois a gente precisa seguir esse roteiro aqui para conseguir fazer o desprovisionamento, que seria o pós-demonstração em cleanup, para a gente poder fazer o desprovisionamento do Kong, para que o AWS Load Balance Control também desprovisione o network load balancer, e depois na sequência a gente vai remover a stack, mas aí a gente faz junto no final do laboratório. Por enquanto é isso, aí agora a gente segue para o passo do laboratório em si, para a gente configurar o Kong, configurar o nosso IDP e brincar um pouco com o JWT.

---

← [Hands on - Simulação Kong loadbalancer](../m05-kind-rate-limiting-e-hands-on/f408-m05-a06-hands-on-simulacao-kong-loadbalancer.md) · [Rate Limit](../m05-kind-rate-limiting-e-hands-on/f408-m05-a08-rate-limit.md) →
