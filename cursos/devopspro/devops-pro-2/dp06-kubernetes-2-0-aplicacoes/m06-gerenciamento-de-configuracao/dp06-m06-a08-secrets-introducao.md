---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Configuração"
aula: 8
titulo: "Secrets - Introdução"
duracao: "04:11"
status: transcrita
conteudo_id: 682
video_id: "bdc8f203-e0be-40e5-8471-4eacf249e905"
temas: []
---

# Secrets - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Configuração](dp06-m06-gerenciamento-de-configuracao.md)

← [ConfigMap - Definindo por valor](../m06-gerenciamento-de-configuracao/dp06-m06-a07-configmap-definindo-por-valor.md) · [Secrets - Criação](../m06-gerenciamento-de-configuracao/dp06-m06-a09-secrets-criacao.md) →

## Transcrição

**[00:00]** Bom, show de bola. Então agora você conseguiu centralizar as configurações da sua aplicação no ConfigMap e conseguiu definir isso no seu pod para que a aplicação seja executada utilizando a configuração da maneira correta. Mas a gente utilizou o ConfigMap, que como eu disse, ele expõe ali os dados de configuração. Eu consigo visualizar de uma forma muito simples. É só abrir lá o ConfigMap que eu consigo ver os valores de configuração. Então, dados sensíveis, como string de conexão, uma chave de autenticação, um token e por aí vai, já não são tão confiáveis de se colocar num ConfigMap, que qualquer pessoa pode acessar. É aí que entra o outro objeto do kubernetes que é utilizado para gerenciamento de configuração que é o secret o secret ele armazena também as informações de configuração você vai armazenar também elementos chave valor, mas esses dados não ficam expostos ali diretamente.

**[01:06]** Por padrão, o secret também não é tão confiável assim. Por quê? Porque ele utiliza um hash em base 64. Então é como se eu estivesse executando um comando base 64 para fazer um hash do conteúdo e ele armazena. para fazer um hash do conteúdo e ele armazena. Então, é muito fácil fazer o decrypt, fazer o rollback e visualizar o conteúdo. Mas o Secret pode ser utilizado de uma maneira integrada com ferramentas de gerenciamento de chaves, como o Vault da HashCorp, as ferramentas de cloud para gerenciamento também de chaves, como o Azure Vault e por aí vai. Então, configurado da maneira correta e sendo utilizado da maneira correta, o Secret vai resolver os seus problemas em relação ao armazenamento de valores mais sensíveis, certo?

**[02:01]** E eu também tenho duas formas de criar criar utilizando linha de comando e também arquivo de manifesto mas o secret ele é um pouco mais complexo que o config map porque eu tenho vários tipos diferentes de secret eu tenho o opac que é o que você vai utilizar na maior parte do tempo para configurar as suas aplicações porque ele trabalha parecido com o config map colocando elementos chave valor você tem o service account token que é o token do seu service account que a gente vai ver mais na frente quando a gente falar sobre service account mas eu consigo pegar as chaves do meu service account utilizando esse secret Eu tenho o arquivo docker config ou docker config json, que armazena informações referentes a credenciais de um registro de docker. Então esse tipo de secret é utilizado para você autenticar em docker ou container registros remotos, que precisam de autenticação quando você não coloca de forma pública.

**[03:07]** A gente vai ver isso mais na frente também, quando a gente falar sobre repositórios privados. Você tem também credenciais para autenticação básica, onde você coloca usuário e senha para fazer algum tipo de autenticação. Tem credenciais para autenticação SSH, que você vai fazer o armazenamento de chaves SSH para fazer autenticação remota, e também TLS, utilizado para armazenar chaves e certificados TLS. Tudo isso a gente vai ver na hora certa, quando for falar sobre armazenamento de repositórios privados, quando a gente falar sobre segurança, sobre service account, sobre TLS no English Control, a gente vai ver todos esses caras. Mas eu quero que você já saiba que eles existem e onde é que você vai utilizar, beleza?

**[03:56]** Bom, agora a gente vai aprender, no próximo vídeo, como criar o Secret, a maneira básica de criar os nossos Secrets, utilizando a forma imperativa e também utilizando a forma declarativa com o arquivo de manifesto.

---

← [ConfigMap - Definindo por valor](../m06-gerenciamento-de-configuracao/dp06-m06-a07-configmap-definindo-por-valor.md) · [Secrets - Criação](../m06-gerenciamento-de-configuracao/dp06-m06-a09-secrets-criacao.md) →
