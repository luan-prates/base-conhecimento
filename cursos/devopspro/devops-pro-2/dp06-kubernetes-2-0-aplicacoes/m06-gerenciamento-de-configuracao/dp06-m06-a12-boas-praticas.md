---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Configuração"
aula: 12
titulo: "Boas práticas"
duracao: "02:08"
status: transcrita
conteudo_id: 686
video_id: "1dfac06a-53d6-4dc1-bcd2-9bc3b0a81e32"
temas: []
---

# Boas práticas

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Configuração](dp06-m06-gerenciamento-de-configuracao.md)

← [Secrets - Definindo por valor](../m06-gerenciamento-de-configuracao/dp06-m06-a11-secrets-definindo-por-valor.md) · [Introdução](../m07-deploy-do-kube-news/dp06-m07-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, show de bola. Então, agora você entendeu como trabalhar com gerenciamento de configuração no Kubernetes, utilizando o ConfigMap e o Secret, também utilizando o Manifesto, mas não é uma boa prática, porque fica ali exposto direto. E eu quero te dar algumas dicas de como você vai utilizar esse gerenciamento de configuração, antes da gente encerrar aqui o capítulo. A primeira dica é a seguinte, não coloca ali a mesma configuração em vários objetos diferentes, em vários config maps, em vários circuits diferentes. Ah, mas aí o valor da chave é diferente para o banco de dados e para a aplicação é diferente também. Cara, utiliza ali a configuração por referência ou por valor. Não fica colocando ali em vários lugares diferentes. Acaba que isso dificulta na hora de você configurar a aplicação na hora que muda algum parâmetro. Outro ponto muito importante é permissionamento de acesso ao objeto.

**[00:56]** Não deixa o ConfigMap ou o SICT acessível para qualquer um, para qualquer usuário. Calma que você vai aprender como fazer isso da maneira correta utilizando o sexo account e rbac mas já fica com isso em mente não deixa qualquer pessoa acessar e os seus objetos gerenciamento de configuração um outro ponto importante é você utilizar o kmf e outra ferramenta para armazenar esses secrets. Você pode, como eu disse, utilizar o HashCorp Vault, você pode utilizar o AWS Key Management Service, eu até coloquei o nome aqui para eu não esquecer, porque eu sou ótimo para esquecer nomes, mas coloquei também aqui o Azure Key Vault, que você pode utilizar também, e o Cloud Key Management, que é do Google. Mas é importante você entender que cada Cloud Provider ele vai ter ali um serviço de gerenciamento de credenciais específico. Então você pode utilizar da Oracle, pode utilizar da IBM, que você vai ter o plugin do Kubernetes para utilizar ali sem problema nenhum.

**[01:58]** Então é importante você seguir essas dicas para você montar o seu ambiente o mais seguro possível e facilitar o gerenciamento de configuração das suas aplicações.

---

← [Secrets - Definindo por valor](../m06-gerenciamento-de-configuracao/dp06-m06-a11-secrets-definindo-por-valor.md) · [Introdução](../m07-deploy-do-kube-news/dp06-m07-a01-introducao.md) →
