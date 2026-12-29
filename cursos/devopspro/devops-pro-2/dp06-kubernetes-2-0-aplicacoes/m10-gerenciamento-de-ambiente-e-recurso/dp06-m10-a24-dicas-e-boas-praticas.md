---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 24
titulo: "Dicas e Boas Práticas"
duracao: "01:51"
status: transcrita
conteudo_id: 755
video_id: "6e1e27d4-895e-4934-8602-a673fc8a2e45"
temas: []
---

# Dicas e Boas Práticas

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Resource Quota - Limitando Objetos](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a23-resource-quota-limitando-objetos.md) · [Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, show de bola. Então, eu espero que você tenha entendido mais sobre como gerenciar o seu ambiente Kubernetes e também os recursos do seu cluster Kubernetes. Revisando aqui só algumas boas práticas, não deixa de trabalhar com o namespace, separando ali os seus projetos por squad, por ambiente, por projeto. Não utilize o namespace default. A gente vai acabar utilizando aqui no curso por uma questão de prática e também para montar aqui os nossos exemplos, uma questão mais didática, mas no dia a dia não é uma boa prática. Não deixe também de definir os resources, requests e limites também nos seus pods, porque vai ser importante para você garantir o recurso computacional necessário para sua aplicação funcionar e também garantir que a sua aplicação não vai estourar ali o máximo que ela precisa de recurso computacional comprometendo ali o nó do Cluster Kubernetes e outras aplicações. E também utilizar o Limit Range para definir essas regras de utilização de recurso a nível de pod, o Ressource Code é para definir ali cada namespace em relação ao consumo de recurso.

**[01:16]** Um ponto muito importante, como você vai fazer para definir ali, para saber quais são os recursos que você vai utilizar, a quantidade de recursos que você vai utilizar é importante você utilizar teste de carga para isso em diversas ferramentas hoje no mercado então eu recomendo que você primeiro coloque a sua aplicação para rodar no ambiente de teste faça ali os testes de carga verifique aí monitorando a sua aplicação quanto de recurso está sendo utilizado e define isso para o seu ambiente de homologação e, é claro, para o de produção. Então, vamos para o próximo capítulo.

---

← [Resource Quota - Limitando Objetos](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a23-resource-quota-limitando-objetos.md) · [Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a01-introducao.md) →
