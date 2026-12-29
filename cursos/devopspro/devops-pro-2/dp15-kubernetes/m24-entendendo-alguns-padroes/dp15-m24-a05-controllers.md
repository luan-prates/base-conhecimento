---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Entendendo alguns padrões"
aula: 5
titulo: "Controllers"
duracao: "01:31"
status: transcrita
conteudo_id: 185
video_id: "0ef2d98b-adff-41c5-bf1c-71118c1c6956"
temas: []
---

# Controllers

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Entendendo alguns padrões](dp15-m24-entendendo-alguns-padroes.md)

← [Ambassador](../m24-entendendo-alguns-padroes/dp15-m24-a04-ambassador.md) · [Operators](../m24-entendendo-alguns-padroes/dp15-m24-a06-operators.md) →

## Transcrição

**[00:00]** Você já deve ter percebido que interagimos com o Kubernetes de uma forma declarativa. Ou seja, eu não mando o Kubernetes aumentar o número de réplicas ou mudo a imagem de um pod. Eu declaro para o Kubernetes que eu desejo ter um número X de réplicas ou eu digo qual imagem eu quero naquele meu deployment. E para lidar com esses estados declarados, eu tenho os controladores que baseado em eventos de mudança de estado, tomam uma decisão sobre o que fazer. Por exemplo, sempre que eu altero a quantidade de réplicas de um deployment, o kubecontroller manager dispara um evento para os controladores interessados naquela mudança, no caso o RepCassette. Aí o RepCassette recebe esse evento de alteração, analisa o estado atual e executa as operações necessárias para alcançar o estado desejado, que pode ser aumentar ou diminuir o número de réplicas dos pods que ele gerencia. E a mesma coisa com o De. Sempre que o Kube Controller Manager dispara um evento de troca de imagem, o deployment recebe esse evento, compara com o estado atual e faz todo aquele processo de atualização que já conhecemos. Esse padrão baseado em controladores e eventos é que faz o Kubernetes ser tão flexível, porque se você quer um comportamento específico para sua aplicação ou para sua infra é possível criar os seus próprios controladores

---

← [Ambassador](../m24-entendendo-alguns-padroes/dp15-m24-a04-ambassador.md) · [Operators](../m24-entendendo-alguns-padroes/dp15-m24-a06-operators.md) →
