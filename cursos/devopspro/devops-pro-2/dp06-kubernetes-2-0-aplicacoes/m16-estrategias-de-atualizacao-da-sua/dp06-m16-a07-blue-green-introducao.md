---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Estratégias de Atualização da sua Aplicação"
aula: 7
titulo: "Blue / Green - Introdução"
duracao: "02:49"
status: transcrita
conteudo_id: 847
video_id: "a8728825-3d56-4d6d-a677-f67a2789dfa0"
temas: []
---

# Blue / Green - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Estratégias de Atualização da sua Aplicação](dp06-m16-estrategias-de-atualizacao-da-sua.md)

← [Ramped - Prática](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a06-ramped-pratica.md) · [Blue / Green - Prática](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a08-blue-green-pratica.md) →

## Transcrição

**[00:00]** Bom, agora a gente vai entender mais sobre uma outra estratégia de deploy utilizada também muito no mercado, que é o Blue-Green Deployment. Sacou, né? Por que eu botei aqui o fundo azul, o fundo verde? É mais ou menos uma referência mesmo ao Blue-Green Deployment. E como é que funciona o Blue-Green Deployment? Quando eu trabalho com o Blue-Green Deployment, a troca de versão é imediataata eu vou estar trabalhando com a minha versão antiga com a minha versão Blue e eu vou chavear para minha versão Green imediatamente mas para isso o que que acontece aqui eu vou estar tudo apontando para minha versão Blue e depois eu vou apontar para o Green. Para isso, para isso acontecer, eu tenho que ter todas as réplicas da minha nova versão, da minha versão Green, rodando antes de fazer essa troca, antes de fazer esse chaveamento. é que você precisa ter muito recurso computacional disponível no seu ambiente.

**[01:05]** Na verdade, você tem que ter o dobro do que você tem atualmente, porque você vai subir toda a sua solução, toda a sua aplicação de uma só vez. Então, normalmente, é a mesma quantidade de recurso computacional que você tem sendo utilizada agora. Então, sei lá, vamos dizer que todas as suas réplicas consomem ali 8 de RAM e 8 vCPUs. Você vai ter que ter 16 de RAM e 16 vCPUs. Eu estou dizendo aqui mais ou menos quanto de recurso do Kubernetes, porque eu vou trabalhar aqui em algum momento, nesse momento imediato, com o recurso dobrado. Porque eu vou ter duas versões da minha aplicação sendo executadas simultaneamente.

**[01:54]** E aí eu vou fazer aqui esse chaveamento. A vantagem de utilizar o Blue Green Deployment é que você realmente tem essa troca de versão imediata. Então não tem essa progressão de troca. Mas ao mesmo tempo você tem esse consumo computacional. Mas também tem um outro ponto muito importante. Quando você precisa fazer um rollback, quando você precisa voltar a versão da sua aplicação, seja qual for o motivo, que deu algum bug ou algo do tipo também é muito fácil de fazer porque você já tem as instâncias anteriores sendo executadas no rapid deployment não você vai ter que voltar ali progressivamente também então é uma boa estratégia mas você precisa ter esse recurso computacional extra certo então agora vamos botar aqui na mão na massa para a gente entender na prática como fazer essa troca de versão utilizando o boolean

---

← [Ramped - Prática](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a06-ramped-pratica.md) · [Blue / Green - Prática](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a08-blue-green-pratica.md) →
