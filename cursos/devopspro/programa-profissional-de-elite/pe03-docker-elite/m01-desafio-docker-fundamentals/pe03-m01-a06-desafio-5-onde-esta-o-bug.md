---
tipo: material
curso: "Programa Profissional de Elite"
disciplina: "Docker Elite"
modulo: "Desafio Docker Fundamentals"
aula: 6
titulo: "Desafio 5: Onde Está o Bug?"
duracao: ""
status: material
conteudo_id: 1189
video_id: ""
temas: []
---

# Desafio 5: Onde Está o Bug?

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Docker Elite](../pe03-docker-elite.md) › [Desafio Docker Fundamentals](pe03-m01-desafio-docker-fundamentals.md)

← [Desafio 4: Ambiente padrão com Docker Compose](../m01-desafio-docker-fundamentals/pe03-m01-a05-desafio-4-ambiente-padrao-com-docker-compose.md) · [Desafio 6: Cada Ambiente no Seu Lugar](../m01-desafio-docker-fundamentals/pe03-m01-a07-desafio-6-cada-ambiente-no-seu-lugar.md) →

## Conteúdo

Depois que os microsserviços começaram a rodar em containers, os desenvolvedores começaram a relatar problemas: "A aplicação está com erro, mas não sabemos por quê!". Sem logs estruturados e sem acesso fácil ao container, o time de suporte está perdido.

Missão:

Analisar o Docker Compose da aplicação e resolver o problema.

1. 

  Rodar os serviços do `docker-compose.yml`.

```
<pre>
```

  `services: postgre: image: postgres:13.16 restart: always environment: POSTGRES_USER: ecommerce POSTGRES_DB: fakeshop POSTGRES_PASSWORD: pg1234 ports: - "5432:5432" volumes: - postgre_data:/var/lib/postgresql/data``

  ecommerce: image: fabricioveronez/fake-shop restart: always environment: DB_HOST: postgre DB_USER: fakeshop DB_PASSWORD: Pg1234 DB_NAME: ecommerce DB_PORT: "5432" FLASK_APP: index.py ports: - "5000:5000" depends_on: - postgre`

  `volumes: postgre_data: `
2. 

  Listar os logs.

  

Entrega:

Entregar o`compose.yml` corrigido no diretório 05-onde-esta-bug:

![Estrutura de pastas](../../_materiais/1189-1.png)

---

← [Desafio 4: Ambiente padrão com Docker Compose](../m01-desafio-docker-fundamentals/pe03-m01-a05-desafio-4-ambiente-padrao-com-docker-compose.md) · [Desafio 6: Cada Ambiente no Seu Lugar](../m01-desafio-docker-fundamentals/pe03-m01-a07-desafio-6-cada-ambiente-no-seu-lugar.md) →
