---
tipo: material
curso: "Programa Profissional de Elite"
disciplina: "Docker Elite"
modulo: "Desafio Docker Images"
aula: 5
titulo: "Desafio 4: Multistage Build"
duracao: ""
status: material
conteudo_id: 1195
video_id: ""
temas: []
---

# Desafio 4: Multistage Build

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Docker Elite](../pe03-docker-elite.md) › [Desafio Docker Images](pe03-m02-desafio-docker-images.md)

← [Desafio 3: ENTRYPOINT vs CMD](../m02-desafio-docker-images/pe03-m02-a04-desafio-3-entrypoint-vs-cmd.md) · [Introdução](../m03-docker-security/pe03-m03-a01-introducao.md) →

## Conteúdo

A Rota42 está melhorando sua solução de processamento de vídeos e recentemente migrou o código do conversor de vídeos de Shell Script para Golang, buscando desempenho e flexibilidade.

Agora, o próximo passo é containerizar essa aplicação de forma eficiente. Atualmente, o time de desenvolvimento criou um Dockerfile simples, mas a imagem gerada está muito grande, pois inclui pacotes de desenvolvimento que não são necessários em produção.

Seu desafio é refatorar a criação da imagem utilizando Multistage Build, garantindo que a imagem final seja leve e eficiente.

Missão:

1. Criar um Dockerfile otimizado utilizando Multistage Build, garantindo que: 

   - A imagem seja a menor possível e garantindo todas as funcionalidades.
   - O contêiner aceite parâmetros dinâmicos para conversão de vídeos.
2. Criar um `compose.yaml` que: 

   - Construa a imagem otimizando o processo de build.
   - Permita rodar o contêiner de forma simples.

Entrega:

- Arquivo `Dockerfile` utilizando Multistage Build.
- Arquivo `compose.yaml` para facilitar a execução.

![Estrutura de pastas](../../_materiais/1195-1.png)

---

← [Desafio 3: ENTRYPOINT vs CMD](../m02-desafio-docker-images/pe03-m02-a04-desafio-3-entrypoint-vs-cmd.md) · [Introdução](../m03-docker-security/pe03-m03-a01-introducao.md) →
