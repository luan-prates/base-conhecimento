---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Configuração"
aula: 10
titulo: "Secrets - Definindo por referência"
duracao: "02:10"
status: transcrita
conteudo_id: 684
video_id: "f8805018-ae3d-48b9-a500-44c897b5f7c1"
temas: []
---

# Secrets - Definindo por referência

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Configuração](dp06-m06-gerenciamento-de-configuracao.md)

← [Secrets - Criação](../m06-gerenciamento-de-configuracao/dp06-m06-a09-secrets-criacao.md) · [Secrets - Definindo por valor](../m06-gerenciamento-de-configuracao/dp06-m06-a11-secrets-definindo-por-valor.md) →

## Transcrição

**[00:00]** Bom, a primeira forma que eu vou mostrar aqui para você de configurar a Secret vai ser por referência. Então, é muito parecido, tá? Todos eles são muito parecidos. Eu vou tirar aqui a configuração que eu fiz via ConfigMap e eu vou fazer aqui da mesma forma que eu fiz no ConfigMap, só que agora com o secret. É importante que as chaves tenham ali o mesmo valor de chave que é necessário para configurar a aplicação. Tem que estar ali com o mesmo nome da variável de ambiente. Então, aqui, mesma coisa, eu vou usar o env from para poder especificar aqui que eu vou utilizar uma config map ou um secret e no caso aqui eu vou utilizar o secret ref você vê que é bem parecido em um utilizo config map ref e o outro secret ref e aí coloco aqui o nome do meu secret no caso coloco aqui o nome que vai estar aqui no meu secret certo? é isso mesmo? é isso mesmo? então agora o que eu vou fazer? kubectl apply-f deployment coloco aqui, ele vai configurar, se executar com CTL get pods ele tá aqui rodando já tá rodando então se eu atualizar ele já pega a aplicação secret no caso eu botei 4.0 a botei né tinha colocado lá 4.0 que eu copiei mas aqui no caso eles estão aqui com oEST utilizando a base 64 certo? Então é muito

**[01:45]** parecido depois que você aprende um é simples replicar ali no outro, porque a sintaxe é praticamente a mesma, onde é config map eu coloco o secret, então essa é a forma de utilizar o secret por referência, agora a gente vai aprender como utilizar apenas o valor de um parâmetro da secret, referenciar a secret por valor.

---

← [Secrets - Criação](../m06-gerenciamento-de-configuracao/dp06-m06-a09-secrets-criacao.md) · [Secrets - Definindo por valor](../m06-gerenciamento-de-configuracao/dp06-m06-a11-secrets-definindo-por-valor.md) →
