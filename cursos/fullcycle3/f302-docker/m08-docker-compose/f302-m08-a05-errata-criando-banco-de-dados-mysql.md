---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Docker-compose"
aula: 5
titulo: "Errata - Criando banco de dados MySQL"
duracao: ""
status: material
conteudo_id: 6970
video_id: ""
temas: []
---

# Errata - Criando banco de dados MySQL

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Docker-compose](f302-m08-docker-compose.md)

← [Configurando app node com docker-compose](../m08-docker-compose/f302-m08-a04-configurando-app-node-com-docker-compose.md) · [Node vs MySQL](../m08-docker-compose/f302-m08-a06-node-vs-mysql.md) →

## Conteúdo

Olá pessoal!

Agora nas novas versões da imagem do MySQL 5.7, a variável MYSQL_USER=root não é aceita, porque o usuário root do banco já é criado por padrão, então lançará um erro dizendo que está se tentando criar um usuário que já existe.

De qualquer forma, mesmo na versões antigas, se quisermos trabalhar com usuário root do banco, esta variável não precisa ser passada. Remova esta variável do seu docker-compose.yaml.

É isso aí pessoa, até a próxima!

---

← [Configurando app node com docker-compose](../m08-docker-compose/f302-m08-a04-configurando-app-node-com-docker-compose.md) · [Node vs MySQL](../m08-docker-compose/f302-m08-a06-node-vs-mysql.md) →
