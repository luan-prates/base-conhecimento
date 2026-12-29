---
tipo: material
curso: "Programa Profissional de Elite"
disciplina: "Docker Elite"
modulo: "Desafio Docker Fundamentals"
aula: 4
titulo: "Desafio 3: Conectando Serviços com Redes Docker"
duracao: ""
status: material
conteudo_id: 1187
video_id: ""
temas: []
---

# Desafio 3: Conectando Serviços com Redes Docker

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Docker Elite](../pe03-docker-elite.md) › [Desafio Docker Fundamentals](pe03-m01-desafio-docker-fundamentals.md)

← [Desafio 2: Onde Foram Parar Nossos Logs ?](../m01-desafio-docker-fundamentals/pe03-m01-a03-desafio-2-onde-foram-parar-nossos-logs.md) · [Desafio 4: Ambiente padrão com Docker Compose](../m01-desafio-docker-fundamentals/pe03-m01-a05-desafio-4-ambiente-padrao-com-docker-compose.md) →

## Conteúdo

Um dos projetos mais importantes da Rota42 é seu blog corporativo, onde a equipe de marketing publica conteúdos sobre produtos e tendências. Mas quando tentaram migrá-lo para Docker, algo deu errado: toda vez que recriam os containers, os dados desaparecem!

Missão:

Criar um ambiente Docker Compose para rodar o blog da Rota42 (WordPress + MySQL), garantindo persistência de dados.

1. Criar um docker compose que seja utilizado para criar todos os componentes necessários para o blog: Um banco de dados MySQL e o Wordpress.
2. Usar as imagens oficiais para a criação dos serviços.
3. Garantir que os dados do MySQL e nem do Wordpress sejam perdidos.

Entrega:

Entregar o arquivo compose.yaml para a criação do blog usando o Docker Compose no diretório 03-blog dentro do repositório:

![Estrutura de pastas](../../_materiais/1187-1.png)

---

← [Desafio 2: Onde Foram Parar Nossos Logs ?](../m01-desafio-docker-fundamentals/pe03-m01-a03-desafio-2-onde-foram-parar-nossos-logs.md) · [Desafio 4: Ambiente padrão com Docker Compose](../m01-desafio-docker-fundamentals/pe03-m01-a05-desafio-4-ambiente-padrao-com-docker-compose.md) →
