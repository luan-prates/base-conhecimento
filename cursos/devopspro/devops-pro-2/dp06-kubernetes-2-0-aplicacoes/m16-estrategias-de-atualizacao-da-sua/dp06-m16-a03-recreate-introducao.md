---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Estratégias de Atualização da sua Aplicação"
aula: 3
titulo: "Recreate - Introdução"
duracao: "03:00"
status: transcrita
conteudo_id: 843
video_id: "a60985c4-f965-442b-b3af-eedc71da605e"
temas: []
---

# Recreate - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Estratégias de Atualização da sua Aplicação](dp06-m16-estrategias-de-atualizacao-da-sua.md)

← [Montando o Ambiente](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a02-montando-o-ambiente.md) · [Recreate - Prática](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a04-recreate-pratica.md) →

## Transcrição

**[00:00]** Bom, o primeiro padrão que eu quero falar com você aqui é o padrão recreate. Esse cara é a forma mais simples de você mudar a versão da sua aplicação, mas também é a mais problemática. Porque o que acontece no padrão recreate? Deixa eu compartilhar aqui a tela. Eu tenho a versão blue da minha aplicação e o objetivo é ir para green, ir para nova versão. Essa aqui é a versão antiga e eu quero ir para a versão nova. Quando eu utilizo o padrão recreate eu simplesmente vou fazer o seguinte eu vou pegar a versão Blue que vai estar aqui sendo executada vou matar ela vou matar todas as todas as réplicas todas as instâncias que estão rodando ali a minha versão Blue para depois criar aqui a versão Green por isso que eu falei que é a forma mais simples de se fazer ali atualização você vai derrubar tudo que tá rodando no seu ambiente agora nesse momento e vai criar ali com a nova versão como você deve estar pensando aí né Putz Fabz, Fabrício, essa versão aí, essa forma de fazer o deploy, essa estratégia de deploy, ela traz downtime para o nosso usuário, para a aplicação.

**[01:14]** É exatamente isso. Ela é tão simples que não tem nenhuma resiliência, não tem nenhuma estratégia de deploy. Você simplesmente vai lá, deleta o antigo e coloca o novo. Quer dizer que você não deve utilizar essa estratégia de entrega, esse método de deploy? Não, não quer dizer isso. Você pode utilizar caso terem disponibilidade da sua aplicação não seja um problema, o que hoje normalmente não é verdade. A gente precisa ter alta disponibilidade, trabalhar 24 por 7 e tudo mais. Mas, por exemplo, ambiente de desenvolvimento. Cara, não tem problema um sistema ficar fora no desenvolvimento por alguns minutos. Então, isso não é um problema. Você pode utilizar o recreate nesse cenário.

**[02:00]** A vantagem de utilizar o recreate é que você não precisa ter recurso computacional extra para fazer esse depósito você pode estar utilizando ali os mesmos recursos computacionais você não precisa escalar o seu cluster kubernetes para poder fazer essa atualização porque você vai estar matando ali antes todas as réplicas da aplicação antiga. Então, é a forma mais econômica, vamos dizer assim, de fazer o deploy da sua aplicação. A desvantagem é realmente o downtime. Então, ou você utiliza em ambientes de desenvolvimento que não precisa ter uma disponibilidade 24x7, ou em aplicações que você pode derrubar e depois recriar tudo sem problema nenhum.

**[02:49]** Normalmente isso não vai acontecer. Então vamos lá entender agora na prática como funciona o recreate, como é que a gente pode fazer isso aqui no Cluster Kubernetes.

---

← [Montando o Ambiente](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a02-montando-o-ambiente.md) · [Recreate - Prática](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a04-recreate-pratica.md) →
