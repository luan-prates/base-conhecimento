---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Build Automatizado"
aula: 8
titulo: "Encerramento"
duracao: "02:26"
status: transcrita
conteudo_id: 18950
video_id: "aa194994-e830-441f-a928-972513e32b41"
temas: []
---

# Encerramento

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Build Automatizado](f425-m03-build-automatizado.md)

← [Demo Cloud Build](../m03-build-automatizado/f425-m03-a07-demo-cloud-build.md) · [Secrets](../m04-recursos-avancados-github-actions/f425-m04-a01-secrets.md) →

## Transcrição

**[00:00]** Bom, e aqui a gente está agora revisando o que a gente aprendeu nesse módulo. O que a gente aprendeu? A gente entendeu, né? A gente criou o nosso primeiro container, a gente pegou a nossa aplicação e empacotou ela dentro de um container, né? A gente gerou uma imagem para a partir dessa imagem ela poder gerar outros containers para melhorar o nosso processo de empacotamento da nossa imagem para a gente resolver aquele problema, né? Da minha máquina funciona, para a gente garantir que em cada ambiente ele sempre vai executar da mesma maneira. A gente também viu algumas formas para melhorar a criação da nossa imagem, deixando através do multistage, onde a gente separa o build e a gente separa o runtime da nossa aplicação, ou seja, a gente tem uma etapa só para criar o build e outra só para gerar a nossa imagem, para deixar ela mais enxuta.

**[00:52]** Menor e mais fácil para fazer o deploy, deixar ela mais rápido, mais ágil e não levar dependências que podem gerar até depois uma vulnerabilidade dentro da nossa aplicação. Bom, a gente também viu o Docker Hub, que é um registro único lá para guardar as imagens, onde a gente pode postar a nossa imagem, a gente registrou a nossa imagem. E aí deixou ela lá no ambiente onde que a gente vai pegar essa imagem, onde a gente colocou no Docker Hub e vai fazer o download dela nos próximos módulos. A gente também viu o Docker Build Cloud, ou seja, um builder remoto onde a gente consegue compartilhar os recursos que a gente tem de cache. Ou seja, quando a gente cria lá uma imagem, a gente gera a nossa aplicação, ela pode... aquilo que não foi modificado não precisa ser refeito.

**[01:43]** Então a gente consegue compartilhar isso entre outros membros do time, entre outros deploys que a gente pode fazer acelerando o nosso processo de desenvolvimento do software. E também viu que ela é uma multi-arquitetura nativa, ou seja, ela pode rodar em várias arquiteturas diferentes. Assim a gente garante que a gente pode construir na nossa máquina, mas garantir que o build da nossa imagem, de onde vai ser deployada a nossa aplicação, vai ser o mesmo do servidor. Bom, e o que a gente vai aprender no próximo módulo? No próximo módulo a gente vai entrar em alguns recursos um pouco avançados que a gente já viu aqui um pouco nessas aulas. A gente vai falar sobre segredos, vai falar sobre cache e algumas formas de otimizar a performance dessa nossa pipeline.

---

← [Demo Cloud Build](../m03-build-automatizado/f425-m03-a07-demo-cloud-build.md) · [Secrets](../m04-recursos-avancados-github-actions/f425-m04-a01-secrets.md) →
