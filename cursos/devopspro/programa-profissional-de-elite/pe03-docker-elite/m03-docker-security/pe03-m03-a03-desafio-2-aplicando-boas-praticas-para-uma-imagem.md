---
tipo: material
curso: "Programa Profissional de Elite"
disciplina: "Docker Elite"
modulo: "Docker Security"
aula: 3
titulo: "Desafio 2: Aplicando Boas Práticas para uma Imagem Docker Segura"
duracao: ""
status: material
conteudo_id: 1198
video_id: ""
temas: []
---

# Desafio 2: Aplicando Boas Práticas para uma Imagem Docker Segura

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Docker Elite](../pe03-docker-elite.md) › [Docker Security](pe03-m03-docker-security.md)

← [Desafio 1: Identificando Vulnerabilidades no Projeto com Docker Scout](../m03-docker-security/pe03-m03-a02-desafio-1-identificando-vulnerabilidades-no.md) · [Desafio 3: Gerando o SBOM da Imagem com Docker Scout](../m03-docker-security/pe03-m03-a04-desafio-3-gerando-o-sbom-da-imagem-com-docker.md) →

## Conteúdo

Após a análise de vulnerabilidades no projeto [Kube News](https://github.com/KubeDev/kube-news), a equipe de desenvolvimento realizou as atualizações necessárias para corrigir problemas nas dependências da aplicação. Agora, o foco da auditoria de segurança está na imagem Docker utilizada para rodar o serviço.

Para garantir que a aplicação atenda aos requisitos de segurança, é necessário avaliar a imagem atual, identificar possíveis melhorias e implementar as devidas correções. O primeiro passo será gerar um relatório detalhado da imagem antes das alterações, revisar a configuração do Dockerfile e, em seguida, implementar otimizações.

A atual versão do Dockerfile usada no projeto é a seguinte:

```
FROM node:23.9.0
WORKDIR /app
COPY package*.json .
RUN npm install
COPY . .
EXPOSE 8080
CMD ["node", "server.js"]
```

E o arquivo `package.json` atualizado, com as correções nas dependências, é o seguinte:

```
{
    "name": "kube-news",
    "version": "1.0.0",
    "description": "",
    "main": "server.js",
    "scripts": {
      "test": "echo Error: no test specified && exit 1",
      "start": "node server.js"
    },
    "author": "",
    "license": "ISC",
    "dependencies": {
      "body-parser": "^1.20.3",
      "ejs": "^3.1.10",
      "express": "^4.21.2",
      "express-prom-bundle": "6.4.1",
      "pg": "8.7.3",
      "pg-hstore": "2.3.4",
      "prom-client": "14.0.1",
      "sequelize": "^6.37.5"
    }
  }

```

Agora que as dependências foram corrigidas, a equipe precisa garantir que a imagem Docker também esteja otimizada e alinhada com os padrões de segurança.

##### Missão

1. Clonar o repositório do Kube News e revisar o Dockerfile atual. Lembre-se de que o código da aplicação fica na pasta src, que deve ser usada como contexto do build.
2. Construir a imagem com o Dockerfile atual e gerar um relatório de vulnerabilidades dela utilizando o Docker Scout, salvando no arquivo `before-fix-report.sarif`.
3. Analisar o Dockerfile com o Hadolint para identificar más práticas e gerar um relatório no arquivo `hadolint-report.txt`.
4. Refatorar o Dockerfile, garantindo que: 

   - A imagem seja otimizada e segura.
   - O ambiente do contêiner seja configurado adequadamente.
5. Construir a nova imagem Docker corrigida.
6. Gerar um relatório de vulnerabilidades da nova imagem corrigida e salvar no arquivo `after-fix-report.sarif`.

##### Entrega

- Relatório `before-fix-report.sarif`, contendo a análise da imagem original.
- Relatório `hadolint-report.txt`, contendo as más práticas identificadas no Dockerfile antes da correção.
- Relatório `after-fix-report.sarif`, contendo a análise da imagem corrigida.
- Arquivo `Dockerfile` atualizado.

![Estrutura de pastas](../../_materiais/1198-1.png)

---

← [Desafio 1: Identificando Vulnerabilidades no Projeto com Docker Scout](../m03-docker-security/pe03-m03-a02-desafio-1-identificando-vulnerabilidades-no.md) · [Desafio 3: Gerando o SBOM da Imagem com Docker Scout](../m03-docker-security/pe03-m03-a04-desafio-3-gerando-o-sbom-da-imagem-com-docker.md) →
