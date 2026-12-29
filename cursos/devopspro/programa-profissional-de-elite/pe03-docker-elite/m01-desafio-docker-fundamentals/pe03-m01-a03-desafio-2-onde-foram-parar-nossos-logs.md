---
tipo: material
curso: "Programa Profissional de Elite"
disciplina: "Docker Elite"
modulo: "Desafio Docker Fundamentals"
aula: 3
titulo: "Desafio 2: Onde Foram Parar Nossos Logs ?"
duracao: ""
status: material
conteudo_id: 1186
video_id: ""
temas: []
---

# Desafio 2: Onde Foram Parar Nossos Logs ?

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Docker Elite](../pe03-docker-elite.md) › [Desafio Docker Fundamentals](pe03-m01-desafio-docker-fundamentals.md)

← [Desafio 1: O Primeiro Container da Rota42](../m01-desafio-docker-fundamentals/pe03-m01-a02-desafio-1-o-primeiro-container-da-rota42.md) · [Desafio 3: Conectando Serviços com Redes Docker](../m01-desafio-docker-fundamentals/pe03-m01-a04-desafio-3-conectando-servicos-com-redes-docker.md) →

## Conteúdo

Agora que os desenvolvedores começaram a usar containers, um novo problema surgiu: os logs desaparecem toda vez que o container é reiniciado. O time de observabilidade está preocupado, pois não consegue monitorar os acessos ao sistema.

Missão:

Criar um volume para armazenar os logs do Nginx de forma persistente.

1. Criar um volume Docker chamado `nginx_logs`.
2. Executar um contêiner `nginx`, montando o volume `nginx_logs` no dirétorio `/var/log/nginx` do container e expondo a página web na porta 8080 da máquina local.
3. Gerar logs acessando a página hospedada no nginx executando localmente o comando `curl http://localhost:8080`.
4. Parar e remover o contêiner.
5. Criar um novo contêiner e validar que os logs antigos ainda existem.

O script deve ser adicionado no diretório 02-container-logs dentro do repositório:

![Estrutura de pastas](../../_materiais/1186-1.png)

---

← [Desafio 1: O Primeiro Container da Rota42](../m01-desafio-docker-fundamentals/pe03-m01-a02-desafio-1-o-primeiro-container-da-rota42.md) · [Desafio 3: Conectando Serviços com Redes Docker](../m01-desafio-docker-fundamentals/pe03-m01-a04-desafio-3-conectando-servicos-com-redes-docker.md) →
