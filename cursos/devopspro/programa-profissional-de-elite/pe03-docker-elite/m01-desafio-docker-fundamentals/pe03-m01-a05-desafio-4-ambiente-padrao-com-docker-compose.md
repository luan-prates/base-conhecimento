---
tipo: material
curso: "Programa Profissional de Elite"
disciplina: "Docker Elite"
modulo: "Desafio Docker Fundamentals"
aula: 5
titulo: "Desafio 4: Ambiente padrão com Docker Compose"
duracao: ""
status: material
conteudo_id: 1188
video_id: ""
temas: []
---

# Desafio 4: Ambiente padrão com Docker Compose

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Docker Elite](../pe03-docker-elite.md) › [Desafio Docker Fundamentals](pe03-m01-desafio-docker-fundamentals.md)

← [Desafio 3: Conectando Serviços com Redes Docker](../m01-desafio-docker-fundamentals/pe03-m01-a04-desafio-3-conectando-servicos-com-redes-docker.md) · [Desafio 5: Onde Está o Bug?](../m01-desafio-docker-fundamentals/pe03-m01-a06-desafio-5-onde-esta-o-bug.md) →

## Conteúdo

O time de desenvolvimento da Rota42 está criando um novo microsserviço em Java, mas os devs reclamam que precisam instalar o PostgreSQL e RabbitMQ localmente. Além disso, não têm uma forma fácil de explorar o banco de dados. Seu desafio agora é padronizar os ambientes para que todos possam desenvolver sem dor de cabeça.

A equipe de desenvolvimento está criando um novo microsserviço, esse microsserviço está sendo desenvolvido utilizando NodeJs ([https://github.com/KubeDev/kube-news](https://github.com/KubeDev/kube-news)) e utiliza o banco de dados PostgreSQL.

Mas a equipe frequentemente reclama pelo fato de ter que instalar o PostgreSQL na máquina e pelo fato de não terem uma ferramenta apropriada para consultar os dados no PostgreSQL.

Missão:

Criar um ambiente completo com PostgreSQL, e uma ferramenta de administração de banco de dados.

Criar um `compose.yml` com:

- Serviço `db` (PostgreSQL).
- Serviço `db_explorer` (pgAdmin).

Todos os serviços devem prever a persistência correta dos seus dados usando volumes e o mapeamento das portas para que a aplicação em NodeJs ( que vai ser executada localhost ) consiga acessar sem problemas.

Entrega:

Entregar o arquivo compose.yaml para a criação do blog usando o Docker Compose no diretório 04-ambiente dentro do repositório:

![Estrutura de pastas](../../_materiais/1188-1.png)

---

← [Desafio 3: Conectando Serviços com Redes Docker](../m01-desafio-docker-fundamentals/pe03-m01-a04-desafio-3-conectando-servicos-com-redes-docker.md) · [Desafio 5: Onde Está o Bug?](../m01-desafio-docker-fundamentals/pe03-m01-a06-desafio-5-onde-esta-o-bug.md) →
