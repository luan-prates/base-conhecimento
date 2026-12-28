---
tipo: material
curso: "Analista de Dados"
disciplina: "Docker do Zero: como usar e criar containers rodando Python"
modulo: "Docker"
aula: 5
titulo: "Quiz 2 – Docker do zero – como usar e criar containers rodando Python"
duracao: ""
status: material
conteudo_id: 82349
video_id: ""
temas: []
---

# Quiz 2 – Docker do zero – como usar e criar containers rodando Python

[Analista de Dados](../../00-analista-de-dados.md) › [Docker do Zero: como usar e criar containers rodando Python](../da18-docker-do-zero-como-usar-e-criar-containers.md) › [Docker](da18-m02-docker.md)

← [Exportando, Removendo, Importando e Reutilizando uma Imagem Docker](../m02-docker/da18-m02-a04-exportando-removendo-importando-e-reutilizando.md) · [Volumes](../m02-docker/da18-m02-a06-volumes.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Compare Docker e Máquinas Virtuais. Qual alternativa descreve corretamente uma característica exclusiva das VMs em relação aos containers Docker?**

- VMs são gerenciadas por uma container engine, como o Docker Engine ou o Podman.
- VMs iniciam em segundos e são ideais para microsserviços e integração contínua.
- VMs compartilham o kernel do sistema operacional host para reduzir o consumo de recursos.
- VMs possuem processos totalmente isolados e não visíveis fora do ambiente virtualizado, pois cada uma executa seu próprio kernel independente do host.

**2. Avalie as afirmações abaixo sobre como o Docker isola um container do sistema operacional e identifique a alternativa que contém apenas as verdadeiras: I. O Docker utiliza namespaces para garantir que cada container tenha uma visão limitada e isolada do sistema. II. Os cgroups são responsáveis por limitar e monitorar o uso de recursos como CPU, memória e rede pelos containers. III. O Union File System cria camadas de arquivos somente leitura para todas as camadas, inclusive a camada de execução do container. IV. Containers compartilham o kernel do host, diferentemente das máquinas virtuais, que possuem kernel próprio.**

- Todas as afirmações são verdadeiras
- Apenas II, III e IV
- Apenas I, II e IV
- Apenas I, II e III

**3. Qual é a principal vantagem do Docker em relação à portabilidade de aplicações?**

- Ele virtualiza o hardware do servidor, permitindo rodar qualquer sistema operacional sem modificações.
- Ele cria uma máquina virtual leve para cada aplicação, isolando completamente o hardware utilizado.
- Ele substitui o sistema operacional do host por um ambiente padronizado, eliminando a necessidade de configurações adicionais.
- Ele empacota a aplicação junto com todas as suas bibliotecas, dependências e configurações, garantindo que ela funcione da mesma forma em qualquer ambiente.

**4. Qual é a diferença entre Docker Engine e Docker Desktop no que diz respeito ao ambiente de uso recomendado?**

- Docker Engine e Docker Desktop são equivalentes em funcionalidade e desempenho, diferindo apenas na interface gráfica disponível no Engine.
- Docker Engine é o núcleo do Docker, recomendado para produção em Linux, enquanto Docker Desktop é voltado para desenvolvimento e testes locais em Windows e macOS, utilizando uma VM internamente.
- Docker Desktop é a versão mais leve do Docker, recomendada para servidores com recursos limitados, enquanto o Engine é voltado para máquinas de desenvolvimento.
- Docker Engine é recomendado para desenvolvimento local em Windows e macOS, enquanto Docker Desktop é indicado para servidores Linux em produção.

**5. Preencha os espaços em branco no comando abaixo, que cria e inicia um container chamado teste-pid a partir da imagem ubuntu, mantendo-o ativo em segundo plano de forma interativa: docker run ___ --name teste-pid ubuntu tail -f /dev/null**

- -p
- -dit
- –rm
- -v

---

← [Exportando, Removendo, Importando e Reutilizando uma Imagem Docker](../m02-docker/da18-m02-a04-exportando-removendo-importando-e-reutilizando.md) · [Volumes](../m02-docker/da18-m02-a06-volumes.md) →
