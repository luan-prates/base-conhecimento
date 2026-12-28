---
tipo: material
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Compose"
aula: 12
titulo: "Resumo do capítulo"
duracao: ""
status: material
conteudo_id: 14669
video_id: ""
temas: []
---

# Resumo do capítulo

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Compose](f402-m09-compose.md)

← [Considerações finais](../m09-compose/f402-m09-a11-consideracoes-finais.md) · [Introdução ao Docker Desktop e Containers](../m10-docker-desktop/f402-m10-a01-introducao-ao-docker-desktop-e-containers.md) →

## Conteúdo

#### 1. **Introdução ao Docker Compose**

O **Docker Compose** é uma ferramenta que permite definir e executar aplicações Docker multicontainer. Com ele, podemos utilizar um arquivo YAML para configurar todos os serviços necessários para a aplicação e, com um único comando, criar e iniciar todos os containers definidos.

**História:**

- **Docker Compose V1:** Lançado em 2014 como uma ferramenta separada, permitia orquestrar containers usando o arquivo `docker-compose.yml`.
- **Docker Compose V2+:** Introduzido para melhorar a integração e desempenho, agora faz parte do Docker CLI como `docker compose` (note o espaço).

**Por que usar o Docker Compose?**

- **Simplicidade:** Gerencia múltiplos containers facilmente.
- **Reprodutibilidade:** Facilita a configuração e compartilhamento de ambientes.
- **Escalabilidade:** Permite escalonar serviços de forma simples.

#### 2. **Criando os Primeiros Serviços**

Começaremos criando dois serviços básicos:

1. **Aplicação Node.js** que se conecta a um MongoDB.
2. **Servidor Nginx** para servir conteúdo estático.

##### **Serviço Node.js**

##### **Estrutura de Arquivos**

- **Diretório:** `./node/`

   - `Dockerfile`
   - `index.js`
   - `package.json`
   - `.env`
   - `.dockerignore`

##### **Código da Aplicação (`index.js`):**

```
const mongoose = require("mongoose");

mongoose
  .connect("mongodb://mongo:27017/test")
  .then(() => console.log("Connected to MongoDB!"))
  .catch((err) => console.log(err));
```

- A aplicação tenta conectar ao MongoDB no host `mongo` na porta `27017`.

##### **Dockerfile da Aplicação:**

```
FROM node:lts-alpineWORKDIR /appCOPY package*.json .RUN npm installCOPY . .CMD ["node", "index.js"]
```

- Usa a imagem `node:lts-alpine` para uma imagem leve.
- Instala as dependências e copia o código da aplicação.

##### **Criando o Serviço no `docker-compose.yml`:**

```
services:  nodeapp:    build:      context: ./node      dockerfile: Dockerfile
```

- **`build`:** Define que o serviço será construído a partir do Dockerfile no diretório `./node`.

##### **Serviço Nginx**

##### **Estrutura de Arquivos**

- **Diretório:** `./nginx-html/`

   - `index.html`

##### **Arquivo `index.html`:**

```
<!DOCTYPE html><html lang="en"><head>
    <meta charset="UTF-8">
    <title>Nginx Container</title></head><body>
    Hello World</body></html>
```

##### **Atualizando o `docker-compose.yml`:**

```
services:  nodeapp:
    # ... (configuração anterior)
  nginx:    image: nginx:latest    ports:
      - "8080:80"
```

- **`image`:** Usa a imagem oficial do Nginx.
- **`ports`:** Mapeia a porta 8080 do host para a porta 80 do container.

#### 3. **Definindo Dependências e Healthchecks**

Nossa aplicação Node.js depende do MongoDB. Vamos adicionar o serviço do MongoDB e configurar dependências e healthchecks.

##### **Adicionando o Serviço MongoDB**

```
services:
  # ... (nodeapp e nginx)
  mongo:    image: mongo:latest
```

##### **Configurando `depends_on` e `healthcheck`**

##### **Atualizando o Serviço MongoDB com Healthcheck**

```
services:
  mongo:
    image: mongo:latest
    healthcheck:
      test: ["CMD", "mongosh", "--eval", "db.adminCommand('ping')"]
      interval: 5s
      retries: 5
      start_period: 10s
      timeout: 5s
```

- **`healthcheck`:** Verifica se o MongoDB está pronto.
- **`test`:** Comando para testar a saúde do serviço.

##### **Atualizando o Serviço Node.js com `depends_on`**

```
services:  nodeapp:    build:      context: ./node      dockerfile: Dockerfile    depends_on:      mongo:        condition: service_healthy
```

- **`depends_on`:** Define que `nodeapp` depende de `mongo`.
- **`condition: service_healthy`:** Garante que o `nodeapp` só inicie após o `mongo` estar saudável.

#### 4. **Trabalhando com Volumes e Bind Mounts**

##### **Persistindo Dados com Volumes**

Para garantir que os dados do MongoDB persistam entre reinicializações, vamos adicionar um volume.

##### **Atualizando o Serviço MongoDB com Volumes**

```
services:  mongo:
    # ... (configurações anteriores)    volumes:
      - mongo_data:/data/db
volumes:  mongo_data:
```

- **`volumes`:** Monta o volume nomeado `mongo_data` no caminho `/data/db` dentro do container.
- **`volumes` no topo:** Declaração do volume nomeado.

##### **Utilizando Bind Mounts para Desenvolvimento**

Para facilitar o desenvolvimento, podemos montar nosso código local dentro do container.

##### **Atualizando o Serviço Node.js com Bind Mount**

```
services:
  nodeapp:
    # ... (configurações anteriores)
    volumes:
      - ./node:/app
```

- **`volumes`:** Monta o diretório local `./node` no caminho `/app` dentro do container.

#### 5. **Variáveis de Ambiente e `env_file`**

##### **Definindo Variáveis no Compose**

Podemos definir variáveis de ambiente diretamente no `docker-compose.yml`.

##### **Adicionando Variáveis ao Serviço Node.js**

```
services:  nodeapp:
    # ... (configurações anteriores)    environment:
      - MY_VAR=123456
```

- **`environment`:** Define variáveis de ambiente para o container.

##### **Usando Arquivos `.env`**

Para evitar expor informações sensíveis e facilitar a gestão de variáveis, podemos usar um arquivo `.env`.

##### **Criando o Arquivo `.env` na Pasta `./node/`**

Conteúdo de `./node/.env`:

```
API_KEY=abcdef12345
```

##### **Atualizando o Serviço Node.js para Usar o `env_file`**

```
services:
  nodeapp:
    # ... (configurações anteriores)
    env_file:
      - ./node/.env
```

- **`env_file`:** Especifica o arquivo contendo variáveis de ambiente.

#### 6. **Gerenciando Redes no Docker Compose**

##### **Criando Redes Personalizadas**

Vamos criar redes personalizadas para isolar nossos serviços.

##### **Definindo Redes no `docker-compose.yml`**

```
networks:
  backend:
  db-net:
  frontend:
```

- **`networks`:** Define as redes que serão usadas pelos serviços.

##### **Conectando Serviços às Redes**

##### **Atualizando o Serviço Node.js com Redes**

```
services:  nodeapp:
    # ... (configurações anteriores)    networks:
      - backend
      - db-net
```

- **`networks`:** Conecta o serviço `nodeapp` às redes `backend` e `db-net`.

##### **Atualizando o Serviço MongoDB com Rede**

```
services:  mongo:
    # ... (configurações anteriores)    networks:
      - db-net
```

- O MongoDB estará na rede `db-net`, permitindo que o `nodeapp` se comunique com ele.

##### **Atualizando o Serviço Nginx com Rede**

```
services:  nginx:
    # ... (configurações anteriores)    networks:
      - frontend
```

- O Nginx estará isolado na rede `frontend`.

#### 7. **Utilizando `extra_hosts` para Acessar o Host**

Para que os containers possam acessar serviços rodando no host, usamos `extra_hosts` com `host.docker.internal`.

##### **Atualizando o Serviço Node.js com `extra_hosts`**

```
services:  nodeapp:
    # ... (configurações anteriores)    extra_hosts:
      - "host.docker.internal:host-gateway"
```

- **`extra_hosts`:** Adiciona uma entrada no `/etc/hosts` do container, permitindo que o nome `host.docker.internal` seja resolvido.

#### 8. **Introdução ao Compose Watch**

O **Compose Watch** é uma ferramenta que permite monitorar alterações nos arquivos e sincronizar com o container em tempo real, facilitando o desenvolvimento.

##### **Configurando o `compose-watch`**

##### **Adicionando o Serviço `nodeapp-watch`**

```
services:
  nodeapp-watch:
    build:
      context: ./node
      dockerfile: Dockerfile
    depends_on:
      mongo:
        condition: service_healthy
    develop:
      watch:
        - path: ./node
          target: /app
          action: sync
          ignore:
            - "./node/node_modules"

        - path: ./node/package.json
          action: rebuild

        - path: ./node/index.js
          target: /app/index.js
          action: sync+restart
    networks:
      - backend
      - db-net
```

- **`develop.watch`:** Configurações para o Compose Watch.

   - **`action: sync`**: Sincroniza arquivos entre host e container.
   - **`action: rebuild`**: Reconstrói a imagem quando o arquivo muda.
   - **`action: sync+restart`**: Sincroniza e reinicia o serviço.

##### **Utilizando o Compose Watch**

- **Comando para Iniciar o Compose Watch:**

```
  docker compose watch
```

- O Compose Watch irá monitorar as alterações nos arquivos e atualizar o container automaticamente.

#### 9. **Arquivo `docker-compose.yml` Completo**

```
services:
  nodeapp:    build:      context: ./node      dockerfile: Dockerfile    depends_on:      mongo:        condition: service_healthy    environment:
      - MY_VAR=123456    env_file:
      - ./node/.env    volumes:
      - ./node:/app    networks:
      - backend
      - db-net    extra_hosts:
      - "host.docker.internal:host-gateway"

  nodeapp-watch:    build:      context: ./node      dockerfile: Dockerfile    depends_on:      mongo:        condition: service_healthy    develop:      watch:
        - path: ./node          target: /app          action: sync          ignore:
            - "./node/node_modules"

        - path: ./node/package.json          action: rebuild

        - path: ./node/index.js          target: /app/index.js          action: sync+restart    networks:
      - backend
      - db-net
  nginx:    image: nginx:latest    ports:
      - "8080:80"    volumes:
      - ./nginx-html:/usr/share/nginx/html    networks:
      - frontend
  mongo:    image: mongo:latest    healthcheck:      test: ["CMD", "mongosh", "--eval", "db.adminCommand('ping')"]      interval: 5s      retries: 5      start_period: 10s      timeout: 5s    volumes:
      - mongo_data:/data/db    networks:
      - db-net
volumes:  mongo_data:
networks:
  db-net:  backend:  frontend:
```

---

← [Considerações finais](../m09-compose/f402-m09-a11-consideracoes-finais.md) · [Introdução ao Docker Desktop e Containers](../m10-docker-desktop/f402-m10-a01-introducao-ao-docker-desktop-e-containers.md) →
