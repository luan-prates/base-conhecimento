---
tipo: material
curso: "Programa Profissional de Elite"
disciplina: "Docker Elite"
modulo: "Desafio Docker Images"
aula: 2
titulo: "Desafio 1: Primeiro Contato com Dockerfile"
duracao: ""
status: material
conteudo_id: 1192
video_id: ""
temas: []
---

# Desafio 1: Primeiro Contato com Dockerfile

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Docker Elite](../pe03-docker-elite.md) › [Desafio Docker Images](pe03-m02-desafio-docker-images.md)

← [Introdução](../m02-desafio-docker-images/pe03-m02-a01-introducao.md) · [Desafio 2: Boas Práticas no Dockerfile](../m02-desafio-docker-images/pe03-m02-a03-desafio-2-boas-praticas-no-dockerfile.md) →

## Conteúdo

A Rota42 possui uma página institucional e atualmente, essa página é hospedada em um servidor e precisa agora ser criado uma imagem Docker para depois migrar para um cluster Kubernetes.

A página é uma simples página estática e deve ser executada em uma imagem base com NGINX.

 

[https://drive.google.com/file/d/1LwGN1E7M71yzfLMfWyTYF6S6JTaWbxAq/view?usp=drive_link](https://drive.google.com/file/d/1LwGN1E7M71yzfLMfWyTYF6S6JTaWbxAq/view?usp=drive_link)

Missão:

1. Criar um Dockerfile que: 

   - Copie o conteúdo da página institucional para a imagem.
   - Crie a imagem de forma que seja a de menor tamanho possível
2. Adicionar um arquivo docker compose que: 

   - Execute um container com a imagem mapeando a porta 8080 da máquina local
   - Tenha a possibilidade de fazer o build da imagem com o comando `docker compose build`

Entrega:

- Arquivo `Dockerfile`.
- Arquivo `compose.yaml`

 

![Estrutura de pastas](../../_materiais/1192-1.png)

---

← [Introdução](../m02-desafio-docker-images/pe03-m02-a01-introducao.md) · [Desafio 2: Boas Práticas no Dockerfile](../m02-desafio-docker-images/pe03-m02-a03-desafio-2-boas-praticas-no-dockerfile.md) →
