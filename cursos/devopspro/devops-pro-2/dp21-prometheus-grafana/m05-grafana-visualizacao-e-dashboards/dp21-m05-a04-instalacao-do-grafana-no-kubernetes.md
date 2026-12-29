---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Grafana - Visualização e Dashboards"
aula: 4
titulo: "Instalação do Grafana no Kubernetes"
duracao: "08:03"
status: transcrita
conteudo_id: 1427
video_id: "37f9b25d-885c-47b4-8c58-93670184c818"
temas: []
---

# Instalação do Grafana no Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Grafana - Visualização e Dashboards](dp21-m05-grafana-visualizacao-e-dashboards.md)

← [Instalação do Grafana com Docker Compose](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a03-instalacao-do-grafana-com-docker-compose.md) · [Os 4 Sinais de Ouro e Planejamento do Dashboard](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a05-os-4-sinais-de-ouro-e-planejamento-do-dashboard.md) →

## Transcrição

**[00:00]** Bom, então agora vamos começar aqui a fazer a instalação do Grafana, só que no Kubernetes. Aqui eu separei só a pasta de instalação do Docker, criei aqui uma pasta Docker com o Compose e o Prometheus e YAML, e vou criar aqui uma nova pasta K8s para colocar aqui tudo que é necessário para fazer a instalação do Grafana e o Prometheus no ambiente Kubernetes. A gente já fez aqui a instalação do Prometheus em vídeos anteriores. Então eu não vou abordar o Prometheus. Eu espero que você já tenha aí. E para fazer a instalação do Grafana é muito parecido com a do Prometheus. Eu posso instalar aqui via Artifact Hub para buscar aqui o Chart para fazer aqui a instalação utilizando o Helm procurando aqui Grafana aqui no caso ele foi um que eu acabei botando aqui mas eu posso vir aqui Grafana buscar aqui e aí tem aqui o Grafana Community que é mantido aqui pela comunidade do Grafana e você pode utilizar esse cara aqui sem problema nenhum.

**[01:09]** Eu não vou fazer isso agora porque eu vou mostrar essa abordagem com o Helm quando a gente for fazer o ambiente de produção. Nesse momento que o foco é mais a navegação no Grafana, é a construção do dashboard, explorar os recursos do Grafana. Vamos fazer a instalação da forma simples e rápida aqui utilizando o manifesto. Eu já tenho aqui manifestos que eu criei para você utilizar nesse primeiro momento de instalação. Aqui eu tenho o da nossa aplicação que a gente está utilizando aqui direto, que é a nossa aplicação de e-commerce. E eu tenho aqui também um manifesto de instalação do Prometheus e do Grafana. Então você pode navegar pelo Helm Chart lá do Artifact Hub para verificar a instalação. Você pode tentar inclusive fazer a instalação também. Inclusive esse manifesto eu gerei utilizando esse Helm Chart. Ou você pode fazer a instalação aqui diretamente.

**[02:09]** mas relaxa que a gente vai fazer instalação ambiente de produção também, ok? Então, vamos lá. Outro ponto importante, você precisa ter também um cluster Kubernetes. Eu aqui, no caso, tenho, se eu executar aqui, kubectl get nodes, eu já vou ter aqui, olha lá, o meu cluster Kubernetes. Esse cluster, ele foi criado na DigitalOcean. Você pode colocar o seu cluster Kubernetes local, utilizando o Kind, K3D, pode rodar na AWS, no Azure, não tem problema nenhum. Se eu executar aqui o kubectl get pod, eu não tenho nenhum pod aqui. Então, eu vou vir aqui agora kubectl apply-f k8s. Aí ele vai aplicar tanto a aplicação quanto o Prometheus e o Grafana.

**[02:56]** Demora um pouquinho, ele vai aplicar todos os objetos, bem extenso, o Prometheus e o Grafana. E ele terminou agora. Se eu executar aqui, kubectl get pod, eu já vou ter aqui os pods já criados. Boa parte ainda está em execução. Se eu executar aqui, kubectl get service, eu vou ter aqui, ele criando aqui também o IP externo e tudo mais. Eu vou esperar ele provisionar o IP e terminar de criar tudo. E aí eu volto aqui, vou cortar e aí a gente volta. Pronto, ele terminou aqui. Se eu executar kubectl get pod ou get po, eu já tenho aqui tudo rodando. Se eu executar cubectl get service osvc eu vou ter aqui ó também a aplicação o grafana e aqui o prometheus aqui ó rodando certo então eu posso acessar aqui a aplicação a gente dá uma olhadinha pegar aqui ó vou acessar vamos lá a aplicação tá rodando vou pegar aqui também o ip do Prometheus. E aí, é claro, depende da sua configuração aí do Kubernetes. Se você estiver rodando local, não vai ter o IP externo, mas tem todo aquele esquema do PortBind que você pode fazer. Se você está com dúvida em relação a isso, tem o curso lá de Kubernetes, que é a parte de PortBind, criação do ambiente local com o KIND, K3D e tudo mais. Beleza, aqui o Prometheus rodou e aí vamos acessar agora aqui o Grafana.

**[04:34]** Ok. Vamos lá. Deixa eu adicionar aqui. Beleza. E lembrando que o manifesto vai estar aí disponível para você também, para você reproduzir esse ambiente aqui. Olha lá. Está rodando. Deixa eu ver aqui. Admin. Admin. Beleza. Aí vai pedir aqui uma nova senha. Eu vou colocar. Vou enviar aqui. E aí, beleza, a interface é igualzinha àquela que a gente viu com o ambiente Docker, utilizando o Docker Compose. Eu tenho aqui a gestão de conexão, onde eu tenho aqui como adicionar os data sources. Vou fazer isso aqui também. Vou fazer o passo a passo igualzinho aqui com você, para você configure junto comigo. E aqui, DataSense, vou adicionar o DataSense. Prometheus, eu tenho aqui todas as opções aqui também, certo? Vem aqui em Prometheus.

**[05:26]** beleza vou colocar aqui a url de conexão deixa eu pegar aqui o endereço que aí tem um ponto importante no docker eu utilizei o nome do serviço aqui eu vou utilizar o nome do serviço também no caso aqui deixa eu até voltar aqui no compose eu utilizei o nome desse serviço aqui que eu declarei prometeus certo Aqui no Kubernetes, mesma coisa, só que aí ele gerou aqui diferente. Prometeu e serve. Aqui, no caso, ele utiliza a porta 80, diferente lá do Docker Compose. Então, aqui, eu vou vir aqui a HTTP, dois pontos, barra, barra. Prometeu e serve. Não preciso colocar mais nada, porque a porta 80 que é a padrão HTTP. Salvo, beleza.

**[06:16]** Olha lá, já funcionou aqui. Se eu vir aqui em Explore, eu consigo procurar aqui as métricas da minha aplicação. Posso até fazer aqui a mesma coisa. Vou botar aqui um barra metrics. Olha lá, tem aqui as minhas métricas. Copio aqui. Vamos lá. Colo. Colo aqui. Posso selecionar aqui por label. Beleza. Posso procurar aqui, por exemplo, por instância. Inclusive, ele mostra várias instâncias. porque no manifesto eu tenho aqui quatro réplicas. Então ele vai mostrar aqui para mim as quatro réplicas. Você vê que a construção, esse query builder ajuda muito na hora de você construir aqui as suas queries. Se você estiver querendo investigar algo, não sabe exatamente como montar e tal, esse cara aqui ajuda bastante. E aí você pode também utilizar aqui o code direto aí executa ó beleza ele já tá aqui exibindo as minhas métricas corretamente aqui direto pelo explorer e aí beleza tem o meu ambiente aqui também rodando com o kubernetes de novo eu vou mostrar depois para vocês como fazer o deploy em produção, mas já pega esse material aqui que vai estar disponível para você, monta o seu ambiente para a gente seguir aqui na construção do dashboard. Aqui nas aulas eu vou utilizar o Docker Compose.

**[07:43]** Faz isso junto comigo porque não faz sentido você, nesse momento que você está estudando, construindo o dashboard, criar um ambiente Kubernetes, colocar um ambiente de cloud, ter essa despesa aí de serviço, aqui no Docker vai dar bom e você pode depois reproduzir lá no Kubernetes. Então, vamos lá.

---

← [Instalação do Grafana com Docker Compose](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a03-instalacao-do-grafana-com-docker-compose.md) · [Os 4 Sinais de Ouro e Planejamento do Dashboard](../m05-grafana-visualizacao-e-dashboards/dp21-m05-a05-os-4-sinais-de-ouro-e-planejamento-do-dashboard.md) →
