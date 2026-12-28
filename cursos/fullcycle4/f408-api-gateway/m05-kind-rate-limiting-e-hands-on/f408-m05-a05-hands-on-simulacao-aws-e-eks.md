---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Kind, Rate limiting e Hands-on"
aula: 5
titulo: "Hands on - Simulação AWS e EKS"
duracao: "01:59"
status: transcrita
conteudo_id: 16260
video_id: "8376f745-637d-4a75-9355-d6892ed7e3d3"
temas: []
---

# Hands on - Simulação AWS e EKS

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Kind, Rate limiting e Hands-on](f408-m05-kind-rate-limiting-e-hands-on.md)

← [Hands on - Simulação API autenticada](../m05-kind-rate-limiting-e-hands-on/f408-m05-a04-hands-on-simulacao-api-autenticada.md) · [Hands on - Simulação Kong loadbalancer](../m05-kind-rate-limiting-e-hands-on/f408-m05-a06-hands-on-simulacao-kong-loadbalancer.md) →

## Transcrição

**[00:00]** Bom, para quem escolheu a parte da configuração do BGTS em cima do Amazon Web Services e EKS, para essa demonstração acho que é importante ter em mente que ela pode ter algum tipo de incorrência de custo na conta. Como a execução vai ser muito direta e muito rápida, eu acredito que não vai ter custos muito relevantes, mas acho que é um ponto de atenção aqui tá como pré-requisito você precisa ter uma conta da WS as credenciais de acesso com essa visão de policies habilitadas para você fazer o provisionamento, configuração de VPC, subnet, etc. O AWS CLI já configurado, o kubectl configurado também e o Helm. Então vamos começar a execução aqui realizando o provisionamento de um CloudFormation que eu tenho aqui já configurado, que ele vai provisionar o EKS e toda a estrutura de rede para podermos fazer o laboratório aqui. Então, no diretório do seu projeto já deve ter os arquivos aqui, que é um arquivo em YAML, que é a configuração do Infrastructure as a Service com base em CloudFormation.

**[01:31]** Vou rodar aqui o comando. Ok, submeteu. Vindo aqui na conta WS, em CloudFormation, ele já deve estar em processo de criação. Eu vou parar o vídeo aqui, e aí a gente volta assim que ele tiver provisionado o cluster.

---

← [Hands on - Simulação API autenticada](../m05-kind-rate-limiting-e-hands-on/f408-m05-a04-hands-on-simulacao-api-autenticada.md) · [Hands on - Simulação Kong loadbalancer](../m05-kind-rate-limiting-e-hands-on/f408-m05-a06-hands-on-simulacao-kong-loadbalancer.md) →
