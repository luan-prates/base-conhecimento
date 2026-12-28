---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Build Automatizado"
aula: 6
titulo: "Build Cloud"
duracao: "06:09"
status: transcrita
conteudo_id: 18948
video_id: "e4392b0a-b0ed-49a9-8943-53a80d4a0390"
temas: []
---

# Build Cloud

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Build Automatizado](f425-m03-build-automatizado.md)

← [Demo CI Docker](../m03-build-automatizado/f425-m03-a05-demo-ci-docker.md) · [Demo Cloud Build](../m03-build-automatizado/f425-m03-a07-demo-cloud-build.md) →

## Transcrição

**[00:00]** Bom, vamos lá. Avançando aqui no nosso treinamento, agora a gente já construiu a nossa pipeline, a gente já fez o build, a gente viu como ela roda lá na nossa pipeline, a gente viu a gente publicando essa imagem lá no nosso Docker Hub, e agora a gente vai falar aqui de mais um recurso que a gente vai utilizar aqui nesse treinamento, que é o Docker Build Cloud. E o que é esse Docker Build Cloud? É um builder remoto gerenciado pela Docker. Lá, quando a gente fez na nossa pipeline, a gente executou o build dentro do GitHub Actions. Então, a gente vai lá, instanciar o nosso runner, executar o nosso runner e o build é construído ali dentro do nosso runner. E o que acontece nesses contextos, né?

**[00:47]** Lembra que a gente colocou lá uns parâmetros sobre cache? A gente até pode utilizar o cache ali, mas quando a gente cria... Aquele cache, quando morre aquela esteira, quando ela é finalizada, o cache também morre. Porque a máquina que ele criou, ela acaba sendo desligada. Aquela máquina virtual que é criada para executar a nossa esteira. E o que acontece? Bom, e quando a gente trabalha com times muito grandes, onde a gente faz muito build da mesma aplicação várias vezes durante o dia, isso acaba ficando um pouco... a gente acaba tendo retrabalho dentro da nossa pipeline quando a gente precisa fazer um build de uma nova funcionalidade ou de um código novo que está subindo lá. Bom, então a ideia aqui é que o build vai sair da nossa máquina, do nosso runner, e vai rodar na nuvem da Docker, onde ele vai poder reaproveitar também o cache.

**[01:45]** Ou seja, a gente não está mudando nada da nossa pipeline aqui, as etapas, mas a gente está mudando o local onde a execução do build acontece. Aqui a gente tem um desenho no slide, onde a gente tem o nosso runner, CI, ou a nossa máquina local, a gente vai enviar esse build para o cloud, e do build para o cloud, ele vai enviar a imagem lá para o nosso Docker Hub. Então, a gente vai mudar o lugar onde o nosso build está acontecendo. Bom, e como que funciona esse build cloud? Na verdade, é mais simples do que parece. Porque o processo não é diferente do que a gente já está executando. A gente já está executando o comando docker build e build.

**[02:32]** Que ele utiliza o BuildKit da Docker para fazer o build das nossas imagens. O que a gente vai mudar agora é o local de onde acontece esse build. E aí o que ele vai fazer? Ele executa lá no ambiente. E ele também garante a criptografia desses dados, porque a gente poderia fazer o build lá remoto e depois enviar de novo o resultado desse build para a nossa máquina. Isso é um bom exemplo de quando acontece localmente. Se a gente quiser executar isso localmente, a gente pode enviar, usar o BuildKit, que já vem junto com o pacote do Docker. A gente pode enviar para a cloud, ele executa, gera a imagem, depois ele baixa para a nossa máquina de novo.

**[03:24]** E esse processo entre o envio dos dados e o download dos dados é feito de maneira criptografada. Quando a gente tem um time com múltiplos desenvolvedores, a gente tem esse benefício de compartilhar o build. Ou seja, quando a gente gera a nossa imagem, e ela já passou por algumas etapas lá, criou algumas camadas, que não precisam ser recriadas porque não houveram modificações, a gente pode reaproveitar isso. E aí a gente acelera o processo do nosso build. Então torna ele mais rápido, mais compartilhado, e aí a gente consegue economizar tempo e recurso. Bom, e dentre os principais benefícios que a gente tem em um build com o Cloud, a gente tem a velocidade. porque a gente tem as máquinas lá mais rápidas, máquinas dedicadas para isso.

**[04:12]** A gente tem o que a gente chama de cache quente, que é o cache lá que vai poder sempre ser reutilizado para quem está mexendo com aquela imagem que a gente está criando. A gente também tem uma consistência também, então a gente pode ter desenvolvedores que trabalham em um MacBook que tem uma arquitetura do chip M1, outros com chip Intel. E aí a gente vai garantir que sempre a imagem vai estar sendo executada no mesmo ambiente e também gerando o mesmo pacote, a mesma imagem para todos os desenvolvedores. Aí tem o cache compartilhado que a gente já comentou. Então se alguém foi lá, um colega ou a própria esteira já criou aquele build, já fez alguma etapa que a gente pode reutilizar.

**[04:58]** Esse é um cache compartilhado. Diferente do que acontece só quando a gente faz na nossa esteira. Quando a gente faz na nossa esteira, o runner que é inicializado durante a execução do pipeline, ele é finalizado e acaba morrendo no final do nosso processo. Ou seja, ele limpa todo o cache, limpa tudo aquilo que ele utilizou de recurso para ficar disponível para as próximas pessoas utilizarem, para os próximos runners. E também aqui é um multi... ele é multi -plataforma, multi -arquitetura nativo. Ou seja, isso aqui é útil quando a gente tem um cluster de deploy diferente da nossa arquitetura da máquina de build. Ou seja, a gente pode utilizar um MacBook, um Linux, um Windows, e no servidor ele vai manter a arquitetura do build. Ou seja, a gente pode deixar a mesma arquitetura de build para o nosso servidor de deploy.

**[05:51]** E agora entendendo essas partes práticas, os benefícios, como funciona, a gente vai lá na nossa pipeline e vai atualizar para enviar esses dados de build para o nosso servidor cloud lá do Docker.

---

← [Demo CI Docker](../m03-build-automatizado/f425-m03-a05-demo-ci-docker.md) · [Demo Cloud Build](../m03-build-automatizado/f425-m03-a07-demo-cloud-build.md) →
