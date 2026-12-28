---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Base de segurança em containers e imagens"
aula: 1
titulo: "Introdução a segurança de containers e imagens"
duracao: "02:39"
status: transcrita
conteudo_id: 16643
video_id: "1d02c25e-c815-4132-a820-82b4c4a5cd1f"
temas: []
---

# Introdução a segurança de containers e imagens

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Base de segurança em containers e imagens](f405-m06-base-de-seguranca-em-containers-e.md)

← [Organização e otimização de instruções do Dockerfile](../m05-otimizacao-de-imagens-docker/f405-m05-a12-organizacao-e-otimizacao-de-instrucoes-do.md) · [Princípio do mínimo privilégio](../m06-base-de-seguranca-em-containers-e/f405-m06-a02-principio-do-minimo-privilegio.md) →

## Transcrição

**[00:01]** Nesta aula, nós vamos iniciar um novo capítulo que vai ser sobre segurança em containers e imagens. A ideia desse capítulo é passar uma base do que é necessário ter, tanto para imagens quanto para containers, para que nós tornemos esse ambiente mais seguro. No que tange à criação das imagens, nós vamos ter uma série de boas práticas e políticas ao montar essas imagens para que elas sejam mais seguras. Nós já vimos algumas dessas boas práticas, como a escolha de uma imagem base. Se você escolher uma imagem base com o mínimo possível de ferramentas, ela tende a ser mais segura. Muita gente fala que a Scratch é a imagem mais segura do mundo e todo mundo deveria escolher. Obviamente, não tem nada ali dentro, não tem como fazer nenhum ataque, não tem nem como analisar a imagem, mas você tem o seu software ali dentro que ele, sim, vai ter brechas de segurança.

**[00:58]** Então existe uma série de boas práticas e políticas que nós vamos ver durante esse capítulo para poder construir essas imagens mais seguras. Mas também existem boas práticas e políticas ao rodar esses containers. O container, como sendo um processo que está isolado, ele precisa também de ter certa privação, dependendo do que você está executando, para que, de fato, não haja brechas ou que a gente mitigue isso. Acho que é importante, quando nós falamos de segurança, Não é ter uma segurança perfeita porque nós não conseguimos ter essa certeza. A questão sempre é reduzir falhas, é mitigar problemas. porque sempre vão ter novos ataques, novas falhas, novos problemas, são descobertos o tempo inteiro. Então, existe uma série de políticas e boas práticas que nós podemos rodar esses containers ainda com mais segurança. E também para o container runtime, independente se você está executando um Kubernetes, um Docker Swarm, que seria a versão do Docker para produção, ou algum outro ambiente, A ferramenta que vai gerenciar os containers também precisa estar bem instalada e bem configurada. Então, existe uma série de políticas e boas práticas no gerenciamento desses containers através do container runtime. Nós não vamos falar especificamente disso nesse capítulo, mas lá no Docker para produção, que nós vamos fazer uma brincadeira com o Docker Swarm, nós vamos ver uma boa configuração desse ambiente. Mas é isso. Então, Vamos aqui na nossa nova mini saga para que a gente agora aprenda a ter muito mais segurança com os nossos containers e imagens.

---

← [Organização e otimização de instruções do Dockerfile](../m05-otimizacao-de-imagens-docker/f405-m05-a12-organizacao-e-otimizacao-de-instrucoes-do.md) · [Princípio do mínimo privilégio](../m06-base-de-seguranca-em-containers-e/f405-m06-a02-principio-do-minimo-privilegio.md) →
