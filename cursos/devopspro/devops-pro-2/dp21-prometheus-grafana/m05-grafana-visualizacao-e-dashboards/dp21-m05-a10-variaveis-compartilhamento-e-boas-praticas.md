---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Grafana - Visualização e Dashboards"
aula: 10
titulo: "Variáveis, Compartilhamento e Boas Práticas"
duracao: "04:59"
status: transcrita
conteudo_id: 1433
video_id: "7915e600-26f8-4b9c-9ce6-14d0eb694f08"
temas: []
---

# Variáveis, Compartilhamento e Boas Práticas

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Grafana - Visualização e Dashboards](dp21-m05-grafana-visualizacao-e-dashboards.md)

← [Construindo o Painel de Saturação](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a09-construindo-o-painel-de-saturacao.md) · [Overview do Módulo](../m06-rules-e-alertmanager/dp21-m06-a01-overview-do-modulo.md) →

## Transcrição

**[00:00]** Legal, então agora a gente tem aqui o nosso dashboard com os quatro sinais de ouro, mas digamos que eu queira pegar esse painel e compartilhar com a minha equipe, para que todo mundo consiga ter um dashboard local no ambiente de desenvolvimento, ou se eu quiser replicar isso em um outro ambiente, ou até fazer um backup desse meu dashboard, se eu quiser fazer isso. Se eu tiver que reproduzir isso, eu vou ter que ficar copiando, colando ali os comandos, montar tudo de novo. Eu não quero fazer isso. Eu quero salvar esse cara e deixar versionado. E aí tem um ponto muito importante. Se você olhar aqui em edição no dashboard e vir aqui em settings, você vai ver aqui, JSON Model. Você vê que, cara, na verdade, um dashboard como esse, ele nada mais é do que um arquivo JSON. E aí, putz, quando a gente trabalha com arquivo JSON, pô, JSON é um arquivo que eu posso versionar, que eu posso utilizar para distribuir e tudo mais. Então, aqui, eu posso fazer isso também. Eu posso exportar esse dashboard e deixar ele salvo para poder utilizar em outros cenários. E aí, para isso, eu vou ver aqui, ó, Exit, Edit, para não estar em edição, E eu tenho aqui, ó, export, export as code, ele vai me dar a opção aqui de exportar esse meu dashboard. E aí eu posso botar aqui um modelo clássico, V1, V2, e aí eu posso utilizar JSON ou YAML. Eu normalmente uso aqui o Classic. E aí eu posso fazer aqui o seguinte, se eu tiver que utilizar internamente e quiser manter os IDs de identificação do meu dashboard, eu posso deixar dessa forma.

**[01:40]** Agora, se eu quiser expor isso externamente, e aí a definição do DataSource e os outros componentes vão variar, eu posso colocar aqui, export for sharing externally, e aí ele vai pedir o input das informações, certo? Então, você pode escolher aqui entre fazer dessa forma, se você for utilizar no seu próprio ambiente, ou botar aqui o externo. eu sempre salvo os dois tá então aqui eu vou botar e vou salvar e aí eu posso vir aqui em download file e fazer aqui o download ou eu posso vir aqui ó em copy to clipboard certo e aí eu venho aqui posso vir aqui eu vou no caso vou copiar aqui pro clipboard mesmo vou dar um code certo e aí eu boto aqui ó dashboard.json e aí coloco aqui beleza ó tenho salvo o meu dashboard certo e aí além disso além de poder fazer essa exportação do meu dashboard eu posso fazer o seguinte Eu não preciso começar em um dashboard do absoluto zero. Eu posso utilizar dashboards prontos, que foram feitos pela minha equipe, que foram feitos pela comunidade. Inclusive, se a gente entrar aqui em grafana.com, no site do Grafana Labs, aqui eu tenho a opção Open Source.

**[03:02]** Certo? E aqui, Dashboard Templates. E aí, aqui, eu tenho vários templates aqui de dashboard para diversos cenários. Inclusive, eu tenho aqui, Docker para Docker Registry. Eu tenho para Kubernetes. A gente vir aqui. Eu tenho aqui para Kubernetes. Vou botar aqui, Kubernetes. Olha lá. Tem aqui o K8s Dashboard, tem para Graph Analog. Tem aqui para Prometheus. Vamos botar aqui Prometheus. eu tenho aqui para dados do Prometheus também aqui ó Prometheus certo eu tenho aqui diversos diferentes eu posso vir aqui e pegar um por exemplo vou pegar aqui um Prometheus 2.0 overview e aí para eu exportar esse cara eu posso pegar aqui ó no dashboard copy id para copiar o id do dashboard se a gente olhar aqui ó Ele tem um ID, cadê? Tá aqui ó, o ID 3662, esse ID aqui, certo? E aí ele vai copiar aqui o ID, e aí eu posso fazer aqui pra exportar. Eu venho aqui em dashboard, boto aqui ó, import, e aí ou eu passo aqui o JSON, aqui pro upload ou colando aqui, ou também posso pegar aqui o ID, download, a lá.

**[04:24]** e aí já faço aqui o import e aí já importa aqui para minhas informações então esse recurso é muito legal quando você tá querendo pegar e um template e editar para construir o seu próprio dashboard beleza bom então com isso concluímos aqui a construção de dashboard com grafana A dica que eu dou é, cara, pega a sua aplicação, pega o seu ambiente, vai testando, vai treinando, vai montando as queries e desenha o seu dashboard. Lembrando sempre de fazer o download do arquivo JSON e versionar no seu repositório.

---

← [Construindo o Painel de Saturação](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a09-construindo-o-painel-de-saturacao.md) · [Overview do Módulo](../m06-rules-e-alertmanager/dp21-m06-a01-overview-do-modulo.md) →
