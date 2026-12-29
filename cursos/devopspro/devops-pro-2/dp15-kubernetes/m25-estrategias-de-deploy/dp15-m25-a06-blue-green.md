---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Estratégias de Deploy"
aula: 6
titulo: "Blue / Green"
duracao: "01:01"
status: transcrita
conteudo_id: 192
video_id: "d168f257-806c-4aa3-9a96-44da7cd1c9f6"
temas: []
---

# Blue / Green

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Estratégias de Deploy](dp15-m25-estrategias-de-deploy.md)

← [Exemplo de Ramped](../m25-estrategias-de-deploy/dp15-m25-a05-exemplo-de-ramped.md) · [Exemplo Blue/ Green](../m25-estrategias-de-deploy/dp15-m25-a07-exemplo-blue-green.md) →

## Transcrição

**[00:00]** A ideia da estratégia Blue-Green é fazer a mudança de versão imediatamente. Então, enquanto as instâncias da versão atual ainda estão em execução, a Blue, as instâncias da nova versão são criadas paralelamente, no caso, a Green. E com todas as réplicas do In-Green lá executando de boa e tudo ok, aí é feita a troca de versão. Ou seja, não tem troca progressiva, é tudo ali numa tacada só. A vantagem é que você tem uma troca mais rápida de versão, mas ao mesmo tempo não é possível analisar a nova versão em um ambiente produtivo antes de fazer a troca definitiva. Além de precisar dobrar a quantidade de recurso computacional no momento que eu estou fazendo o deploy porque em algum momento você vai ter as instâncias do blue e green rodando ao mesmo tempo em paralelo consumindo o dobro de recurso que você utiliza normalmente bora ver como funciona o blue green

---

← [Exemplo de Ramped](../m25-estrategias-de-deploy/dp15-m25-a05-exemplo-de-ramped.md) · [Exemplo Blue/ Green](../m25-estrategias-de-deploy/dp15-m25-a07-exemplo-blue-green.md) →
