---
tipo: material
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Docker Init"
aula: 7
titulo: "Resumo do capítulo"
duracao: ""
status: material
conteudo_id: 14668
video_id: ""
temas: []
---

# Resumo do capítulo

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Docker Init](f402-m11-docker-init.md)

← [Considerações finais](../m11-docker-init/f402-m11-a06-consideracoes-finais.md)

## Conteúdo

#### 1. **O que é o `docker init`**

O `docker init` é um comando introduzido para simplificar a criação de arquivos `Dockerfile` e `docker-compose.yml` em projetos que ainda não os possuem. Ele analisa o código-fonte do seu projeto e gera automaticamente templates otimizados, facilitando o processo de containerização de aplicações.

**Principais benefícios:**

- **Automação:** Gera arquivos de configuração Docker automaticamente.
- **Boas práticas:** Os templates seguem as melhores práticas recomendadas pela Docker.
- **Otimizações:** Inclui otimizações de cache e suporte a builds multiplataforma.
- **Flexibilidade:** Suporta várias linguagens e permite personalização posterior.

**Como usar:**

Basta navegar até o diretório do seu projeto e executar:

```

docker init
```

O comando irá interagir com você para coletar informações sobre o projeto e, em seguida, gerar os arquivos necessários.

#### 2. **Projeto Go com `docker init`**

Vamos criar um projeto simples em Go e usar o `docker init` para gerar os arquivos de configuração.

##### **Passo a Passo:**

1. 

  **Crie um diretório para o projeto e navegue até ele:**

```

 mkdir my-go-app
 cd my-go-app
```

2. 

  **Inicie um módulo Go:**

```

 go mod init my-go-app
```

3. 

  **Crie um arquivo `main.go`:**

```

 package main

 import (
     "fmt"
     "net/http"
 )

 func handler(w http.ResponseWriter, r *http.Request) {
     fmt.Fprintf(w, "Hello, Docker!")
 }

 func main() {
     http.HandleFunc("/", handler)
     http.ListenAndServe(":8080", nil)
 }
```

4. 

  **Execute `docker init`:**

```

 docker init
```

  **Durante a interação:**

   - **Select the application platform:** Go
   - **Name of the service:** server (padrão)
   - **Which port does your server application listen on?:** 8080
   - **Would you like to include Compose files?:** Yes
   - **Which version of Go do you want to use?:** (padrão ou escolha a versão desejada)

##### **Análise detalhada do Dockerfile Go**

Vamos analisar o `Dockerfile` gerado linha por linha.

```

# syntax=docker/dockerfile:1
```

- **Linha 1:** Define a sintaxe da linguagem de Dockerfile a ser usada. Especifica que usaremos os recursos da versão 1 do Dockerfile, permitindo usar recursos mais avançados como `RUN --mount`.

```

ARG GO_VERSION=1.23.1
FROM --platform=$BUILDPLATFORM golang:${GO_VERSION} AS build
WORKDIR /src
```

- **`ARG GO_VERSION=1.23.1`:** Define uma variável de build `GO_VERSION` com a versão do Go a ser usada.
- **`FROM --platform=$BUILDPLATFORM golang:${GO_VERSION} AS build`:** Especifica a imagem base, permitindo builds multiplataforma com `-platform`. Usa a variável `GO_VERSION` para selecionar a versão do Go.
- **`WORKDIR /src`:** Define o diretório de trabalho dentro do container.

```

RUN --mount=type=cache,target=/go/pkg/mod/ \
    --mount=type=bind,source=go.mod,target=go.mod \
    go mod download -x
```

- **`RUN --mount=type=cache,target=/go/pkg/mod/`:** Utiliza um cache para o diretório de módulos do Go, acelerando builds subsequentes.
- **`-mount=type=bind,source=go.mod,target=go.mod`:** Faz um bind mount do arquivo `go.mod` para evitar copiá-lo para o container, aproveitando o cache.
- **`go mod download -x`:** Baixa as dependências definidas em `go.mod`.

```

ARG TARGETARCH
```

- **`ARG TARGETARCH`:** Recebe a arquitetura alvo do build (por exemplo, `amd64`, `arm64`), permitindo builds multiplataforma.

```

RUN --mount=type=cache,target=/go/pkg/mod/ \
    --mount=type=bind,target=. \
    CGO_ENABLED=0 GOARCH=$TARGETARCH go build -o /bin/server ./cmd/server
```

- **`-mount=type=cache,target=/go/pkg/mod/`:** Reutiliza o cache dos módulos Go durante o build.
- **`-mount=type=bind,target=.`:** Faz um bind mount do diretório atual, evitando copiar o código para o container.
- **`CGO_ENABLED=0 GOARCH=$TARGETARCH go build -o /bin/server ./cmd/server`:** Compila o binário Go para a arquitetura alvo, desabilitando CGO para builds estáticos.

```

FROM alpine:latest AS final
```

- **`FROM alpine:latest AS final`:** Inicia uma nova etapa de build chamada `final`, usando a imagem mínima `alpine`.

```

RUN --mount=type=cache,target=/var/cache/apk \
    apk --update add \
        ca-certificates \
        tzdata \
        && \
        update-ca-certificates
```

- **`-mount=type=cache,target=/var/cache/apk`:** Utiliza cache para os pacotes APK, acelerando builds futuros.
- **`apk --update add ...`:** Instala certificados raiz e dados de fuso horário necessários.

```

ARG UID=10001
RUN adduser \
    --disabled-password \
    --gecos "" \
    --home "/nonexistent" \
    --shell "/sbin/nologin" \
    --no-create-home \
    --uid "${UID}" \
    appuser
USER appuser
```

- Cria um usuário não privilegiado `appuser` com UID 10001 para executar o aplicativo, seguindo boas práticas de segurança.

```

COPY --from=build /bin/server /bin/
```

- Copia o binário compilado da etapa `build` para a imagem final.

```

EXPOSE 8080
ENTRYPOINT [ "/bin/server" ]
```

- **`EXPOSE 8080`:** Documenta que o container expõe a porta 8080.
- **`ENTRYPOINT [ "/bin/server" ]`:** Define o executável que será iniciado quando o container for executado.

##### **Análise do `compose.yaml` Go**

```

services:
  server:
    build:
      context: .
      target: final
    ports:
      - 8080:8080
```

- **`services`:** Define os serviços que compõem a aplicação.
- **`server`:** Nome do serviço principal.
- **`build`:**

   - **`context: .`:** Define o diretório atual como contexto de build.
   - **`target: final`:** Especifica que o alvo do build é o estágio `final` do Dockerfile (multi-stage build).
- **`ports`:**

   - **`8080:8080`:** Mapeia a porta 8080 do host para a porta 8080 do container.

#### 3. **Projeto Node.js com `docker init`**

Agora, vamos criar um projeto simples em Node.js e usar o `docker init`.

##### **Passo a Passo:**

1. 

  **Crie um diretório para o projeto e navegue até ele:**

```

 mkdir my-node-app
 cd my-node-app
```

2. 

  **Inicie um projeto Node.js:**

```

 npm init -y
```

3. 

  **Instale dependências necessárias (exemplo: express):**

```

 npm install express
```

4. 

  **Crie um arquivo `index.js`:**

```

 const express = require('express');
 const app = express();

 app.get('/', (req, res) => {
   res.send('Hello, Docker!');
 });

 app.listen(3000, () => {
   console.log('App listening on port 3000');
 });
```

   - **Importante:** O `node_modules` está no `.dockerignore` para não ser copiado para o contexto de build, garantindo que as dependências sejam instaladas dentro do container.
5. 

  **Execute `docker init`:**

```

 docker init
```

  **Durante a interação:**

   - **Select the application platform:** Node.js
   - **Name of the service:** server (padrão)
   - **Which port does your server application listen on?:** 3000
   - **Would you like to include Compose files?:** Yes
   - **Which version of Node.js do you want to use?:** (padrão ou escolha a versão desejada)

##### **Análise detalhada do Dockerfile Node.js**

```

# syntax=docker/dockerfile:1
```

- **Linha 1:** Define a sintaxe da linguagem de Dockerfile versão 1.

```

ARG NODE_VERSION=21.1.0

FROM node:${NODE_VERSION}-alpine
```

- **`ARG NODE_VERSION=21.1.0`:** Define a versão do Node.js a ser usada.
- **`FROM node:${NODE_VERSION}-alpine`:** Usa a imagem base do Node.js na versão especificada, baseada no Alpine Linux para uma imagem leve.

```

ENV NODE_ENV production

WORKDIR /usr/src/app
```

- **`ENV NODE_ENV production`:** Define a variável de ambiente `NODE_ENV` como `production`.
- **`WORKDIR /usr/src/app`:** Define o diretório de trabalho.

```

RUN --mount=type=bind,source=package.json,target=package.json \
    --mount=type=bind,source=package-lock.json,target=package-lock.json \
    --mount=type=cache,target=/root/.npm \
    npm ci --omit=dev
```

- **`-mount=type=bind,source=package.json,target=package.json`:** Faz bind mount do `package.json`.
- **`-mount=type=bind,source=package-lock.json,target=package-lock.json`:** Faz bind mount do `package-lock.json`.
- **`-mount=type=cache,target=/root/.npm`:** Utiliza cache para o diretório do NPM, acelerando builds futuros.
- **`npm ci --omit=dev`:** Instala as dependências de produção, garantindo builds reprodutíveis.

```

USER node
```

- Executa o restante das instruções como o usuário não privilegiado `node`.

```

COPY . .
```

- Copia o código da aplicação para o container. Como `node_modules` está no `.dockerignore`, essa pasta não será copiada, evitando conflitos.

```

EXPOSE 3000

CMD node index.js
```

- **`EXPOSE 3000`:** Documenta que o container expõe a porta 3000.
- **`CMD node index.js`:** Comando que será executado quando o container iniciar.

##### **Análise do `compose.yaml` Node.js**

```

services:
  server:
    build:
      context: .
    environment:
      NODE_ENV: production
    ports:
      - 3000:3000
```

- **`services`:** Define os serviços.
- **`server`:** Nome do serviço.
- **`build`:**

   - **`context: .`:** Usa o diretório atual como contexto de build.
- **`environment`:**

   - **`NODE_ENV: production`:** Define variável de ambiente.
- **`ports`:**

   - **`3000:3000`:** Mapeia a porta 3000 do host para o container.

#### 4. **Projeto de Propósito Geral com `docker init`**

Vamos criar um projeto sem especificar uma linguagem, para ver como o `docker init` lida com ele.

##### **Passo a Passo:**

1. 

  **Execute `docker init`:**

```

 docker init
```

  **Durante a interação:**

   - **Select the application platform:** Other
   - **Name of the service:** (padrão)
   - **Would you like to include Compose files?:** Yes

##### **Análise detalhada do Dockerfile Propósito Geral**

```

# syntax=docker/dockerfile:1
```

- Define a sintaxe da linguagem de Dockerfile versão 1.

```

FROM alpine:latest as base
```

- **`FROM alpine:latest as base`:** Usa a imagem `alpine` como base para as etapas seguintes.

```

FROM base as build
RUN echo -e '#!/bin/sh\n\
echo Hello world from $(whoami)! In order to get your application running in a container, take a look at the comments in the Dockerfile to get started.'\
> /bin/hello.sh
RUN chmod +x /bin/hello.sh
```

- **`FROM base as build`:** Inicia a etapa de build.
- Cria um script `hello.sh` que imprime uma mensagem.
- **`chmod +x /bin/hello.sh`:** Torna o script executável.

```

FROM base AS final

ARG UID=10001
RUN adduser \
    --disabled-password \
    --gecos "" \
    --home "/nonexistent" \
    --shell "/sbin/nologin" \
    --no-create-home \
    --uid "${UID}" \
    appuser
USER appuser

COPY --from=build /bin/hello.sh /bin/

ENTRYPOINT [ "/bin/hello.sh" ]
```

- Inicia a etapa final usando a imagem `base`.
- Cria um usuário não privilegiado `appuser`.
- Copia o script `hello.sh` da etapa de build.
- Define o comando de entrada para executar o script.

#### 5. **Entendendo o Uso de Secrets no `docker-compose.yml`**

Nos exemplos dos arquivos `compose.yaml`, há uma seção comentada que demonstra como adicionar um banco de dados PostgreSQL com uso de secrets.

##### **Seção de Exemplo no `compose.yaml`:**

```

services:
  server:
    # ... (configurações do serviço)
    depends_on:
      db:
        condition: service_healthy
  db:
    image: postgres
    restart: always
    user: postgres
    secrets:
      - db-password
    volumes:
      - db-data:/var/lib/postgresql/data
    environment:
      - POSTGRES_DB=example
      - POSTGRES_PASSWORD_FILE=/run/secrets/db-password
    expose:
      - 5432
    healthcheck:
      test: [ "CMD", "pg_isready" ]
      interval: 10s
      timeout: 5s
      retries: 5
volumes:
  db-data:
secrets:
  db-password:
    file: db/password.txt
```

##### **Análise e Explicação:**

- **`secrets`:** Define um secret chamado `db-password` que será carregado a partir do arquivo `db/password.txt`.
- **`db`:** Serviço do PostgreSQL. 

   - **`secrets`:** O serviço usa o secret `db-password`.
   - **`environment`:**

      - **`POSTGRES_PASSWORD_FILE=/run/secrets/db-password`:** Informa ao PostgreSQL para usar o arquivo de secret para obter a senha.
- **`depends_on`:** O serviço `server` depende do `db` e aguarda até que ele esteja saudável.

##### **Uso de Secrets no Docker Compose:**

- **No Docker Swarm:**

   - **Secrets** são armazenados de forma segura e distribuídos para os nós do Swarm.
   - **Segurança:** Os secrets são criptografados e gerenciados pelo Swarm, garantindo que apenas serviços autorizados tenham acesso.
- **No Docker Compose (Standalone):**

   - **Limitações:** O uso de `secrets` no Docker Compose tradicional não fornece o mesmo nível de segurança que no Swarm.
   - **Implementação:** Os secrets são montados como arquivos simples no container, sem criptografia adicional.
   - **Finalidade:** Facilita a gestão de credenciais em ambiente de desenvolvimento, mas não deve ser considerado seguro para produção.

##### **Segurança e Criptografia de Secrets:**

- **Docker Swarm:**

   - **Criptografia:** Secrets são criptografados em trânsito e em repouso.
   - **Protocolos:** Usa TLS para comunicação segura entre nós.
   - **Armazenamento:** Mantidos no Raft log do Swarm, que é criptografado.
   - **Acesso Controlado:** Apenas serviços que declaram necessidade podem acessar os secrets.
- **Docker Compose (Standalone):**

   - **Sem Criptografia Avançada:** Os secrets são montados como arquivos nos containers.
   - **Recomendação:** Não é recomendado para armazenar informações sensíveis em produção.

---

← [Considerações finais](../m11-docker-init/f402-m11-a06-consideracoes-finais.md)
