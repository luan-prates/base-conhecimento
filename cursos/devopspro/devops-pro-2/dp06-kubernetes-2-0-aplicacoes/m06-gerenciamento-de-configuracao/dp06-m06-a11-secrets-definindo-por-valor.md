---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Configuração"
aula: 11
titulo: "Secrets - Definindo por valor"
duracao: "03:48"
status: transcrita
conteudo_id: 685
video_id: "7aadb584-65d7-4ab8-8d30-fcc45d9205db"
temas: []
---

# Secrets - Definindo por valor

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Configuração](dp06-m06-gerenciamento-de-configuracao.md)

← [Secrets - Definindo por referência](../m06-gerenciamento-de-configuracao/dp06-m06-a10-secrets-definindo-por-referencia.md) · [Boas práticas](../m06-gerenciamento-de-configuracao/dp06-m06-a12-boas-praticas.md) →

## Transcrição

**[00:00]** Agora vamos fazer aqui a configuração do nosso secret aqui na nossa aplicação, sendo por valor. Mas para a gente utilizar por valor, eu vou mudar aqui o nome das chaves novamente. Eu vou pegar aqui e vou colocar config aqui no final, igual a gente fez lá com o config map. Então, coloco aqui, beleza não coloco aqui dessa forma e agora que que eu vou fazer aqui eu vou dar um clear e vou executar o kubectl delete-f passando aqui tudo dá para deletar tudo e a gente criar aqui do zero? Se eu criar aqui novamente, deixa eu dar um apply aqui para você ver.

**[00:52]** Kubectl apply menos f. O que vai acontecer? Ele vai pegar o valor default. Aqui já foi. Kubectl get pod. Ele já está aqui rodando. Então, se eu pegar aqui e atualizar lá tá com valor de fogo de novo porque dessa forma via referência ele não entende que isso aqui são as variáveis que eu quero utilizar porque estão diferentes as chaves estão com valores diferentes da variável que eu especifiquei na aplicação. Então, agora, vou utilizar por valor. Para isso, deleto aqui de novo, certo? E eu vou declarar da mesma forma que eu fiz antes com o config map.

**[01:37]** Eu vou colocar aqui o env, de novo, vou especificar aqui o name, que no caso vai ser o app name sem o config certo dessa forma aqui e aí eu vou botar o value from só que ao invés de utilizar o config map eu vou utilizar o secret e aí eu coloco aqui secret key ref certo dessa forma aqui e aí eu coloco o nome do meu secret no caso aqui é o app secret certo e eu boto aqui a chave, o key vai ser o appname underscore config, dessa forma aqui, beleza?

**[02:32]** Vamos até testar aqui, vamos testar aqui só com esse cara, você vai ver que o primeiro ele vai alterar, aqui ó, beleza, já está até rodando, se eu vir aqui ó, olha lá a lá e pegou o primeiro mas não pegou os outros dois mas não tem problema a gente vai fazer ele pegar agora agorinha a gente pega aqui né e coloca E aí eu altero aqui para o appVersion. Certo? Cadê aqui o appName? Aí está aqui. Boto aqui o appVersion. Aqui o appVersion também. E aqui o appAutor. Coloco aqui o appName.

**[03:19]** E aqui o appAutor. Dessa forma aqui. E aí se eu aplicar de novo num apply eu alterei aqui a aplicação se eu atualizar deixa eu ver se já está rodando já foi agora foi aí já rodou aqui se eu atualizar agora ele pega 4.0 e fabrício veronesa então dessa forma eu consigo trabalhar com o secret

---

← [Secrets - Definindo por referência](../m06-gerenciamento-de-configuracao/dp06-m06-a10-secrets-definindo-por-referencia.md) · [Boas práticas](../m06-gerenciamento-de-configuracao/dp06-m06-a12-boas-praticas.md) →
