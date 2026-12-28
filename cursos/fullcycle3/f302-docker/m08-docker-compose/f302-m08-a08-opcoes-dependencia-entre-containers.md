---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Docker-compose"
aula: 8
titulo: "Opções - Dependência entre containers"
duracao: ""
status: material
conteudo_id: 9828
video_id: ""
temas: []
---

# Opções - Dependência entre containers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Docker-compose](f302-m08-docker-compose.md)

← [Dependência entre containers](../m08-docker-compose/f302-m08-a07-dependencia-entre-containers.md) · [Desafio](../m09-desafio/f302-m09-a01-desafio.md) →

## Conteúdo

wait-for-it

Na gravação do curso o Wesley utilizou o dockerize para realizar a sincronização entre serviços de containers Docker.

Atualmente o dockerize funciona perfeitamente em ambientes Linux e Windows, mas no MacBook M1 recebemos relatos de problemas de compatibilidade, por isso estamos disponibilizando uma alternativa que supre 100% o uso em comparação ao dockerize e funciona em todas as arquiteturas citadas, além disto é bem mais leve que ele.

Abaixo o repositório com informações sobre a configuração e pontos importantes sobre o wait-for-it.

[https://github.com/codeedu/docker-wait-for-it ](https://github.com/codeedu/docker-wait-for-it)

docker - healthcheck

Uma outro opção nativa do Docker é o healthcheck, com ele podemos verificar a integridade de um determinado container x e, caso ele esteja com o status = healthy, um container y pode se conectar à ele.

No repositório abaixo temos mais informações sobre a utilização desta opção.

[https://github.com/devfullcycle/docker-healthcheck](https://github.com/devfullcycle/docker-healthcheck)

---

← [Dependência entre containers](../m08-docker-compose/f302-m08-a07-dependencia-entre-containers.md) · [Desafio](../m09-desafio/f302-m09-a01-desafio.md) →
