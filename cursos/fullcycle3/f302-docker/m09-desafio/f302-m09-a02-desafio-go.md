---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Desafio"
aula: 2
titulo: "Desafio Go"
duracao: ""
status: material
conteudo_id: 6749
video_id: ""
temas: []
---

# Desafio Go

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Desafio](f302-m09-desafio.md)

← [Desafio](../m09-desafio/f302-m09-a01-desafio.md) · [Nginx com Node.js](../m09-desafio/f302-m09-a03-nginx-com-node-js.md) →

## Conteúdo do material

**Objetivo**

Neste desafio, você deve criar e publicar uma imagem Docker que execute uma aplicação desenvolvida em **Go Lang**. O foco principal é a eficiência e otimização: você deve aplicar técnicas de construção de imagens para garantir que o tamanho final seja extremamente reduzido.

 

**Comportamento Esperado**

Ao executarmos o container baseado na sua imagem publicada no Docker Hub, o resultado deve ser exatamente a impressão da mensagem abaixo no terminal:

```
Full Cycle Rocks!!
```

 

Vale a pena dar uma conferida no próprio site da Go Lang para aprender como fazer um "Olá mundo".

 

**Exemplo de Execução (CLI)** O avaliador rodará o seguinte comando:

`docker run nome-da-imagem`

 

**Requisitos Técnicos**

**1. Linguagem:** A aplicação deve ser desenvolvida em Go.

**2. Tamanho da Imagem:** A imagem final publicada deve ter **menos de 2MB**.

- *Dica:* A imagem oficial do Go pode ser grande demais para este requisito. Pesquise sobre técnicas de otimização de imagens Docker e tipos de imagens base para conseguir reduzir o tamanho.

**3. Publicação:** A imagem deve estar publicada e pública no Docker Hub.

**Tecnologias Obrigatórias**

- 

  Linguagem: Go
- 

  Containerização: Docker
- 

  Registry: Docker Hub

**Estrutura Sugerida do Projeto**

**├── Dockerfile # Configuração da imagem**

**├── main.go # Código fonte da aplicação em Go**

**├── go.mod # Gerenciador de dependências (se necessário)**

**└── README.md # Instruções e link da imagem**

 

**Entregável**

1. 

  Link do Repositório: O link para o repositório público (GitHub, GitLab, etc.) contendo o código-fonte e o Dockerfile.
2. 

  README com Instruções: O arquivo README.md é o guia para o avaliador e deve obrigatoriamente conter:

- O link direto para a sua imagem no Docker Hub.
- O comando exato para baixar e rodar a imagem (ex: docker run seu-usuario/fullcycle).

 

**Regras de Entrega**

1. 

  Repositório Único: É obrigatória a entrega de apenas um projeto por repositório.
2. 

  Branch Principal: Todo o código deve estar na branch main.
3. 

  Documentação: Certifique-se de que o README.md esteja na raiz do projeto e contenha todas as informações listadas no item "Entregável".

---

← [Desafio](../m09-desafio/f302-m09-a01-desafio.md) · [Nginx com Node.js](../m09-desafio/f302-m09-a03-nginx-com-node-js.md) →
