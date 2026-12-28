---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Build Automatizado"
aula: 3
titulo: "Registry"
duracao: "06:16"
status: transcrita
conteudo_id: 18945
video_id: "94d7e86b-bdce-4c51-b541-5f3048c2a6ca"
temas: []
---

# Registry

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Build Automatizado](f425-m03-build-automatizado.md)

← [Dockerfile](../m03-build-automatizado/f425-m03-a02-dockerfile.md) · [Dockerhub](../m03-build-automatizado/f425-m03-a04-dockerhub.md) →

## Transcrição

**[00:00]** Fala galera, tudo bom? Agora a gente vai falar sobre o Registry. O que é o Registry? Depois que a gente foi lá e fez o nosso build da nossa imagem, a gente ainda está executando ela no local. A gente não entregou essa imagem em nenhum lugar, ou seja, ela ainda está lá dentro da nossa pipeline. E o que é o Registry? O Registry é assim como a gente tem o nosso repositório para o código fonte, a gente tem o Registry, que é onde a gente guarda as nossas imagens. E para que ele serve? Ele serve para guardar as nossas imagens. Bom, se vocês lembrarem, lá no nosso arquivo Dockerfile, a gente sempre declara um FROM de uma imagem base. Essa imagem base está armazenada em algum lugar.

**[00:46]** E é assim que a gente vai fazer aqui na nossa aplicação. O Registry vai ser a ponte entre o nosso CI, que é o nosso Continuous Integration, com o Continuous Deployment, ou Continuous Delivery. Por quê? O que ele vai fazer? Ele serve como uma ponte. Ele é o que liga o nosso build com o nosso deploy. Então, depois que a gente faz o build através da nossa pipeline, essa imagem está pronta para ela ser depois deployada no nosso servidor. Mas como que o nosso Kubernetes... Ou como o nosso servidor vai acessar essa imagem para fazer o deploy? É aí que entra o nosso registry. É o local onde moram as nossas imagens. É de lá que as nossas etapas mais para frente vão puxar as nossas imagens para fazer o deploy.

**[01:37]** Bom, e aqui a gente tem uma imagem explicando como está o nosso fluxo. Então, a gente criou o nosso Dockerfile, onde ele faz o build, gera a imagem e a gente consegue executar essa imagem local. Como a gente mostrou na nossa demo anterior, onde ela criou um container. Só que se a gente só faz isso, ela está pronta para executar só na nossa máquina. Ela ainda não está acessível para a gente fazer o deploy. Então o que acontece? Quando a gente faz o build da nossa imagem, quando a gente cria a nossa imagem, a gente pega e faz um push para esse registro, que é lá o nosso repositório de imagens. Existem vários no mercado que a gente vai falar. Daqui a pouquinho. Então, a gente salva essa imagem lá no nosso registro e essa imagem fica acessível no nosso próximo passo lá de deploy, o nosso Kubernetes ir lá, pegar essa imagem e poder fazer o deploy dentro do nosso servidor.

**[02:33]** E mais de um benefício, né, é que essa imagem sempre vai estar versionada. Ou seja, a gente pode colocar uma versão de aplicação e disponibilizar em alguns servidores. Isso é muito bom quando a gente precisa fazer alguns testes de versão, liberar versão para um público específico. Então, a gente pode permitir que algumas máquinas estejam acessíveis e direcionar o acesso para essas máquinas. Então, esse aqui é o resumo de como funciona essa nossa arquitetura. E aqui nessa imagem está o resumo de como funciona esse fluxo de comunicação. Bom, e a gente tem diferentes tipos de Docker Registry, né? E aqui, né, a gente tem os serviços públicos hospedados na nuvem. Isso são empresas que disponibilizam, né, esse registry para salvar as imagens lá.

**[03:21]** E se conectar com outras plataformas na nuvem. A gente também tem os próprios provedores de cloud, eles têm as ferramentas deles. Por exemplo, a Amazon tem o Amazon Elastic Container Registry. O famoso ECR, é lá que ficam salvas as imagens do Docker para serem utilizadas dentro do contexto, dentro da conta AWS. O Google também tem o próprio registro de artefatos dele. Bom, tem o serviço do Google, o do Google é o Registro de Artefatos do Google, o GAR. A Microsoft, através da Azure, também tem o serviço dela, que é o Registro de Containers do Azure, que é o ACR. A gente tem também o Registro de Containers do GitLab, que é já totalmente integrado com a plataforma deles de CI e CD.

**[04:07]** A gente também tem alguns registros privados, hospedados, que é quando as empresas precisam criar o próprio registro de imagens Docker deles para não estar acessível ao público, para não estar acessível na internet como um todo. Bom, isso também a gente tem um serviço local do Docker, que é o Docker Registry, que a gente consegue executar local onde a gente cria, né, esse registro de imagens local e todas as imagens que a gente vai criando, a gente vai colocando lá. A gente também tem um hardware que é um serviço de código aberto, onde ele tem uma camada boa de segurança e validação de vulnerabilidade e um controle de acesso baseado nas funções. E o hardware é a base do GitHub Container Registry, ou seja, ele foi o GitHub que criou o projeto dele com base no hardware.

**[05:01]** Esse do GitHub é totalmente integrado com o GitHub Actions, que foi o que a gente falou no nosso curso. A gente poderia utilizar aqui nos próximos passos esse registry para salvar as nossas imagens, mas aqui no nosso treinamento a gente vai utilizar o Docker Hub. que a gente vai usar além do serviço de registrar as imagens, a gente vai usar outras capacidades que têm no Docker Hub, como, por exemplo, o Build in Cloud, onde a gente consegue ter uma performance melhor, tirando da nossa máquina local o build, tirando no GitHub Actions e colocando diretamente no servidor Docker. Bom, e aqui a gente também tem o Docker Hub. E aqui um lembrete, todo o Docker Hub é um registro. Mas nem todo registro é um Docker Hub.

**[05:52]** Como a gente já viu aqui no nosso exemplo, a gente tem diversos tipos de registro, mas nem todos são um Docker Hub. Porque o Docker Hub é exclusivo da empresa Docker. Ele é a plataforma mais famosa, onde contém as principais imagens do mercado. Lá é a nossa fonte, a principal fonte para a utilização de imagens.

---

← [Dockerfile](../m03-build-automatizado/f425-m03-a02-dockerfile.md) · [Dockerhub](../m03-build-automatizado/f425-m03-a04-dockerhub.md) →
