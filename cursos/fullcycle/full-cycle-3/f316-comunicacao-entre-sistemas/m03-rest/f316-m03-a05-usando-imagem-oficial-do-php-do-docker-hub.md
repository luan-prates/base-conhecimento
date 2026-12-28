---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "REST"
aula: 5
titulo: "Usando imagem oficial do PHP do Docker Hub"
duracao: ""
status: material
conteudo_id: 7023
video_id: ""
temas: []
---

# Usando imagem oficial do PHP do Docker Hub

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [REST](f316-m03-rest.md)

← [Instalando Laminas API Tools](../m03-rest/f316-m03-a04-instalando-laminas-api-tools.md) · [Content Negotiation na Pratica](../m03-rest/f316-m03-a06-content-negotiation-na-pratica.md) →

## Conteúdo

Olá pessoal, tudo bem?

Na última aula eu usei a imagem PHP da Microsoft disponível no VSCode que já vem com PHP e Composer, mas tem alunos que preferem testar com a imagem PHP oficial que está no Docker Hub. Esta imagem não vem com o Composer instalado.

Para instala-lo na imagem, precisamos criar um Dockerfile:

```
FROM composer as composer

FROM php:VERSION

COPY --from=composer /usr/bin/composer /usr/bin/composer
```

Desta forma, através do multi-stage build do Docker, pegamos uma imagem do Composer e copiamos o executável dele para a imagem PHP.

É isso aí pessoal, até a próxima.

---

← [Instalando Laminas API Tools](../m03-rest/f316-m03-a04-instalando-laminas-api-tools.md) · [Content Negotiation na Pratica](../m03-rest/f316-m03-a06-content-negotiation-na-pratica.md) →
