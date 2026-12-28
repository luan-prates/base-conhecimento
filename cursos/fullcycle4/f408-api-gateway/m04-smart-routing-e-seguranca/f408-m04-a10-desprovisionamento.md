---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Smart Routing e segurança"
aula: 10
titulo: "Desprovisionamento"
duracao: "01:53"
status: transcrita
conteudo_id: 16255
video_id: "02fe92be-73f6-4d4b-a43f-861b5f090d7c"
temas: []
---

# Desprovisionamento

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Smart Routing e segurança](f408-m04-smart-routing-e-seguranca.md)

← [Politicas de acesso](../m04-smart-routing-e-seguranca/f408-m04-a09-politicas-de-acesso.md) · [Kind](../m05-kind-rate-limiting-e-hands-on/f408-m05-a01-kind.md) →

## Transcrição

**[00:00]** Bom, se você executou o provisionamento utilizando o AWS e EKS, a gente tem dois passos para poder fazer o desprovisionamento. E é muito importante que você faça isso na sequência para que seu CloudFormation não fique travado, aguardando o recurso serem desprovisionados. O primeiro passo seria a gente fazer a desinstalação do Kong, porque ao a gente desinstalar o Kong, ele vai indicar que aquele network load balancer que a gente provisionou, ele não é mais necessário, e aí o AWS Load Balancer Control, ele irá identificar isso e desprovisionar o network load balancer. Então, vamos só executar esse comandinho aqui maravilha é só aguardar o cong desinstalado então agora se a gente vier aqui no nosso EC2 load balancer não temos mais load balancer, ótimo, agora a gente só precisa desinstalar a stack. Então vou submeter aqui o pedido de remoção do CloudFormation, submetido. Se a gente vier aqui em CloudFormation, delete in progress. Então agora é mais aguardar que a deleção concluir com sucesso e aí o seu ambiente já está com todos os recursos desprovisionados.

---

← [Politicas de acesso](../m04-smart-routing-e-seguranca/f408-m04-a09-politicas-de-acesso.md) · [Kind](../m05-kind-rate-limiting-e-hands-on/f408-m05-a01-kind.md) →
