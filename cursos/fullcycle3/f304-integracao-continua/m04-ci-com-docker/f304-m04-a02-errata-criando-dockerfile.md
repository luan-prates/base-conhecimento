---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Integração contínua"
modulo: "CI com Docker"
aula: 2
titulo: "Errata - Criando Dockerfile"
duracao: ""
status: material
conteudo_id: 10119
video_id: ""
temas: []
---

# Errata - Criando Dockerfile

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Integração contínua](../f304-integracao-continua.md) › [CI com Docker](f304-m04-ci-com-docker.md)

← [Criando Dockerfile](../m04-ci-com-docker/f304-m04-a01-criando-dockerfile.md) · [Gerando build da imagem via CI](../m04-ci-com-docker/f304-m04-a03-gerando-build-da-imagem-via-ci.md) →

## Conteúdo

Na aula **Criando Dockerfile**, na época da gravação o Wesley utilizou a imagem **golang:latest** e ele até fala do risco de utilizar uma versão **:latest** e foi utilizado a versão latest.

Hoje utilizando o latest, ao fazer o build recebemos um erro no terminal e precisamos mudar a composição do arquivo Dockerfile:

```
FROM golang:1.19

WORKDIR /app

RUN go mod init teste

COPY . .

RUN go build -o math

CMD ["./math"]
```

Definindo uma versão mais atual (golang:1.19), devemos adicionar um comando para criar o arquivo go.mod e dentro dele teremos as dependências do nosso código, muito parecido com um arquivo package.json no caso de node ou um composer.json do PHP.

---

← [Criando Dockerfile](../m04-ci-com-docker/f304-m04-a01-criando-dockerfile.md) · [Gerando build da imagem via CI](../m04-ci-com-docker/f304-m04-a03-gerando-build-da-imagem-via-ci.md) →
