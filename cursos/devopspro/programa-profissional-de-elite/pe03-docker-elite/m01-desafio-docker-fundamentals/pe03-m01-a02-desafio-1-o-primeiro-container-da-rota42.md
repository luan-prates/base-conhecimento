---
tipo: material
curso: "Programa Profissional de Elite"
disciplina: "Docker Elite"
modulo: "Desafio Docker Fundamentals"
aula: 2
titulo: "Desafio 1: O Primeiro Container da Rota42"
duracao: ""
status: material
conteudo_id: 1185
video_id: ""
temas: []
---

# Desafio 1: O Primeiro Container da Rota42

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Docker Elite](../pe03-docker-elite.md) › [Desafio Docker Fundamentals](pe03-m01-desafio-docker-fundamentals.md)

← [Introdução](../m01-desafio-docker-fundamentals/pe03-m01-a01-introducao.md) · [Desafio 2: Onde Foram Parar Nossos Logs ?](../m01-desafio-docker-fundamentals/pe03-m01-a03-desafio-2-onde-foram-parar-nossos-logs.md) →

## Conteúdo

O CTO precisa que a equipe tenha um contato inicial com Docker. Mas ninguém quer parar o que está fazendo para aprender algo "difícil". Então, seu primeiro desafio é **mostrar como rodar um container na prática** e quebrar esse mito.

**Missão:**

Criar um script para rodar um container básico do Nginx e outros comandos básicos, mostrando que Docker é simples e eficiente.

Crie um script `run_containers.sh` que:

- Baixe a imagem `nginx`.
- Inicie um contêiner `nginx`, nomeando-o `meu-servidor`.
- Liste todos os contêineres em execução.
- Pare e remova o contêiner.
- Liste todos os containers.

O script deve ser adicionado no diretório 01-primeiro-container dentro do repositório:

![Estrutura de pastas](../../_materiais/1185-1.png)

---

← [Introdução](../m01-desafio-docker-fundamentals/pe03-m01-a01-introducao.md) · [Desafio 2: Onde Foram Parar Nossos Logs ?](../m01-desafio-docker-fundamentals/pe03-m01-a03-desafio-2-onde-foram-parar-nossos-logs.md) →
