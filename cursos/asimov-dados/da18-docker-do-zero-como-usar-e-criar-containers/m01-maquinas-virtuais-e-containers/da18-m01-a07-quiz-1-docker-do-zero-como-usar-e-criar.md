---
tipo: material
curso: "Analista de Dados"
disciplina: "Docker do Zero: como usar e criar containers rodando Python"
modulo: "Máquinas Virtuais e Containers"
aula: 7
titulo: "Quiz 1 – Docker do Zero: como usar e criar containers rodando Python"
duracao: ""
status: material
conteudo_id: 82347
video_id: ""
temas: []
---

# Quiz 1 – Docker do Zero: como usar e criar containers rodando Python

[Analista de Dados](../../00-analista-de-dados.md) › [Docker do Zero: como usar e criar containers rodando Python](../da18-docker-do-zero-como-usar-e-criar-containers.md) › [Máquinas Virtuais e Containers](da18-m01-maquinas-virtuais-e-containers.md)

← [Namespaces – Experimento com Hostname](../m01-maquinas-virtuais-e-containers/da18-m01-a06-namespaces-experimento-com-hostname.md) · [O que é o Docker](../m02-docker/da18-m02-a01-o-que-e-o-docker.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Preencha o espaço em branco no comando abaixo, utilizado para adicionar um usuário chamado fulano ao grupo docker, permitindo executar comandos Docker sem sudo: sudo usermod ___ docker fulano**

- –add-group
- -aG
- –join
- -g

**2. Compare os conceitos de cgroups e namespaces no Linux. Qual alternativa descreve corretamente a diferença entre eles?**

- Cgroups isolam a visão que um processo tem do sistema (como rede e processos visíveis), enquanto namespaces controlam quanto de CPU e memória um processo pode consumir.
- Cgroups e namespaces fazem exatamente a mesma coisa: ambos limitam o uso de recursos do sistema por processos específicos.
- Cgroups são utilizados exclusivamente por máquinas virtuais, enquanto namespaces são exclusivos de containers Docker.
- Cgroups controlam e limitam o uso de recursos como CPU e memória por grupos de processos, enquanto namespaces isolam a visão que um processo tem do sistema operacional, como rede, PIDs e hostname.

**3. Avalie as afirmações abaixo sobre as diferenças entre Máquinas Virtuais e Containers e assinale a alternativa que contém apenas afirmações verdadeiras: I. Containers compartilham o kernel do sistema operacional host, enquanto VMs possuem um kernel próprio. II. Máquinas Virtuais são gerenciadas por uma engine como o Docker, enquanto containers utilizam um hipervisor. III. Containers são mais leves e iniciam em segundos, enquanto VMs podem levar minutos para inicializar. IV. VMs oferecem maior isolamento do que containers, pois possuem sistema operacional completo e independente.**

- Apenas I, III e IV
- Apenas II e III
- Todas as afirmações são verdadeiras
- Apenas I e II

**4. Analise o trecho de comandos abaixo e identifique o que ele representa: docker run -d --name teste-nginx nginx docker ps docker stop teste-nginx docker start teste-nginx docker stop teste-nginx docker rm teste-nginx**

- A exportação e importação de um container Docker para outro sistema.
- Um processo de instalação do Docker Engine no sistema operacional.
- O ciclo completo de criação, verificação, parada, reinício e remoção de um container Docker.
- A criação de uma imagem Docker personalizada a partir de um Dockerfile.

**5. Qual das alternativas abaixo define corretamente um ambiente de execução reproduzido?**

- Um ambiente isolado que impede que processos de uma aplicação interfiram em outras.
- Um ambiente virtualizado que utiliza um hipervisor para simular hardware físico.
- Um ambiente que executa múltiplos sistemas operacionais simultaneamente no mesmo hardware.
- Um ambiente computacional configurado para ser idêntico ou extremamente semelhante ao ambiente original, evitando o problema do “mas roda na minha máquina”.

---

← [Namespaces – Experimento com Hostname](../m01-maquinas-virtuais-e-containers/da18-m01-a06-namespaces-experimento-com-hostname.md) · [O que é o Docker](../m02-docker/da18-m02-a01-o-que-e-o-docker.md) →
