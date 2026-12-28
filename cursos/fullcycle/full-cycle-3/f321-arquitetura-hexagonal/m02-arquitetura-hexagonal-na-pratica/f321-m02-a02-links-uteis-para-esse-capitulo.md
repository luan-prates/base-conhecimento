---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 2
titulo: "Links úteis para esse capítulo"
duracao: ""
status: material
conteudo_id: 6979
video_id: ""
temas: []
---

# Links úteis para esse capítulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Repositório do projeto](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a01-repositorio-do-projeto.md) · [Setando ambiente](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a03-setando-ambiente.md) →

## Conteúdo

**Trabalhe com Docker para setar seu ambiente com mais facilidade:**

```

FROM golang:1.16

WORKDIR /go/src
ENV PATH="/go/bin:${PATH}"

RUN go get -u github.com/spf13/cobra@latest && \
    go install github.com/golang/mock/mockgen@v1.5.0 && \
    go install github.com/spf13/cobra-cli@latest

RUN apt-get update && apt-get install sqlite3 -y

RUN usermod -u 1000 www-data
RUN mkdir -p /var/www/.cache
RUN chown -R www-data:www-data /go
RUN chown -R www-data:www-data /var/www/.cache
USER www-data

CMD ["tail", "-f", "/dev/null"]
```

**Vídeos auxiliares sobre Golang:**

[Entenda mais sobre *ponteiros na Golang](https://www.youtube.com/watch?v=-FiBp1OeZF0)

---

← [Repositório do projeto](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a01-repositorio-do-projeto.md) · [Setando ambiente](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a03-setando-ambiente.md) →
