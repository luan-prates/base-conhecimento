---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Estratégias de Deploy"
aula: 8
titulo: "Canary"
duracao: "01:07"
status: transcrita
conteudo_id: 194
video_id: "30a6dc60-c5ef-4d04-81b6-e6882d6532c4"
temas: []
---

# Canary

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Estratégias de Deploy](dp15-m25-estrategias-de-deploy.md)

← [Exemplo Blue/ Green](../m25-estrategias-de-deploy/dp15-m25-a07-exemplo-blue-green.md) · [Exemplo Canary](../m25-estrategias-de-deploy/dp15-m25-a09-exemplo-canary.md) →

## Transcrição

**[00:00]** O nome Canary vem da época que os mineradores levavam com eles um canário para as minas. Assim, eles conseguiam saber se existia algum gás como metano ou monóxido de carbono em excesso. Porque caso o canário morresse, tinha esse gás lá e era hora de meter o pé da mina. Aqui a gente não carrega canário nenhum, mas a ideia é colocar a nova versão junto com a versão atual, mas distribuindo em uma amostra bem reduzida. nenhum, mas a ideia é colocar a nova versão junto com a versão atual, mas distribuindo em uma amostra bem reduzida, digamos uns 10% por exemplo, então para cada 10 requisições que chegarem para o serviço uma vai para a nova versão e eu consigo analisar o comportamento do ambiente de produção e conforme eu vou vendo que está tudo certo certo vou aumentando a proporção até fazer a troca total. Usar o canary me ajuda a ter uma visão do comportamento dessa nova versão em um cenário real e ao mesmo tempo conseguindo ter controle sobre a taxa de erros, mas ao mesmo tempo a troca de versão pode levar bastante tempo. Bora ver como podemos fazer um canary deploy.

---

← [Exemplo Blue/ Green](../m25-estrategias-de-deploy/dp15-m25-a07-exemplo-blue-green.md) · [Exemplo Canary](../m25-estrategias-de-deploy/dp15-m25-a09-exemplo-canary.md) →
