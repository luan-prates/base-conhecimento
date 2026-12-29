---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Estratégias de Atualização da sua Aplicação"
aula: 9
titulo: "Canary - Introdução"
duracao: "02:37"
status: transcrita
conteudo_id: 849
video_id: "25c25b1b-408b-4dab-b446-5c5073a350fa"
temas: []
---

# Canary - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Estratégias de Atualização da sua Aplicação](dp06-m16-estrategias-de-atualizacao-da-sua.md)

← [Blue / Green - Prática](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a08-blue-green-pratica.md) · [Canary - Prática](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a10-canary-pratica.md) →

## Transcrição

**[00:00]** Agora vamos falar sobre o Canary Deployment, ou a gente também chama de Deploy Canário. E qual é a ideia do Deploy Canário, do Canary Deployment? É você ir fazendo a troca de versão progressivamente. Mas um pouco diferente do Rampage Deployment, que vai fazendo a troca progressivamente de uma forma mais automática ou direta, vamos dizer assim, no Canary Deployment eu vou fazendo aos pouquinhos. Eu vou colocando ali réplicas da nova versão, verifico se estabilizou, se está tudo funcionando corretamente e depois vou aumentando até a troca ser feita de forma completa. até a troca ser feita de forma completa. Inclusive, o Kennedy Deployment se chama assim justamente por conta das minas antigas. Porque lá atrás, quando se trabalhava nas minas, na extração de carvão, o que acontecia?

**[01:09]** de manhã, essas paradas, o que que acontecia? Por conta dos gases tóxicos, os mineiros, eles andavam ali com um canário na gaiola e caso esse canário tivesse algum problema, ficasse sufocado ali, por ele ser menor e ser mais sensível aos gases, os mineiros sabiam que tinha gases tóxicos e saíam ali da mina, daquela área ali da mina. Então a ideia é justamente essa. Só que aqui a gente não vai matar canário nenhum não, a gente vai simplesmente progressivamente aumentar a quantidade de réplicas da nova versão da nossa aplicação. Caso tenha algum problema, a gente consegue fazer o rollback rapidamente. A vantagem dessa abordagem é que você consegue testar a nova versão no ambiente de produção, progressivamente ver se está tudo ocorrendo como realmente se deve acontecer.

**[02:05]** A desvantagem é que você, para fazer o processo de atualização, ele demora mais. Ele é mais eficiente para teste, para verificar, para ter mais confiabilidade e estabilidade da aplicação, mas ele demora muito mais, porque você vai aumentando aos pouquinhos. Mas também o rollback é bem rápido se você tiver ali no início principalmente 10% 20% é rápido você fazer ali o rollback certo então vamos fazer aqui o canary deployment no ambiente 100% kubernetes

---

← [Blue / Green - Prática](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a08-blue-green-pratica.md) · [Canary - Prática](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a10-canary-pratica.md) →
