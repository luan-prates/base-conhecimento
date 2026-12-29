---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Estratégias de Deploy"
aula: 2
titulo: "Recreate"
duracao: "00:50"
status: transcrita
conteudo_id: 188
video_id: "b1e9accf-3e4e-4b1a-86c7-cdc2cfce4d2f"
temas: []
---

# Recreate

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Estratégias de Deploy](dp15-m25-estrategias-de-deploy.md)

← [Introdução](../m25-estrategias-de-deploy/dp15-m25-a01-introducao.md) · [Exemplo de Recreate](../m25-estrategias-de-deploy/dp15-m25-a03-exemplo-de-recreate.md) →

## Transcrição

**[00:00]** O padrão recreate é o único aqui que vai ter um downtime. Usando o recreate, todas as instâncias da versão atual são encerradas e só quando tudo foi encerrado com sucesso, as instâncias da nova versão começam a ser criadas. Essa estratégia é a mais simples e que consome menos recurso extra. Na verdade, não consome recurso extra, porque uma nova versão só sobe quando a antiga já não existe mais. Você pode usar essa forma em ambientes de desenvolvimento, ou onde você não precisa garantir resposta contínua para o seu usuário. No Kubernetes, eu consigo fazer essa estratégia configurando o strategy no meu deployment.

**[00:46]** Vamos ver como fazer isso agora utilizando o Kubernetes.

---

← [Introdução](../m25-estrategias-de-deploy/dp15-m25-a01-introducao.md) · [Exemplo de Recreate](../m25-estrategias-de-deploy/dp15-m25-a03-exemplo-de-recreate.md) →
