---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Elastic Stack"
aula: 7
titulo: "Para usuários Linux"
duracao: ""
status: material
conteudo_id: 7201
video_id: ""
temas: []
---

# Para usuários Linux

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Elastic Stack](f309-m02-elastic-stack.md)

← [Iniciando com Elasticsearch e Kibana](../m02-elastic-stack/f309-m02-a06-iniciando-com-elasticsearch-e-kibana.md) · [Visão geral do Kibana](../m02-elastic-stack/f309-m02-a08-visao-geral-do-kibana.md) →

## Conteúdo

Olá pessoal, tudo bem?

Nós modificamos as variáveis de ambiente do ElasticSearch no docker-compose.yaml, descrito na aula "Iniciando com Elasticsearch e Kibana", para ficar compatível com o ambiente Linux. As modificações estão no repositório

[https://github.com/codeedu/fc2-observabilidade-elastic](https://github.com/codeedu/fc2-observabilidade-elastic)

Antes de executar o docker-compose up, crie a rede observability com o comando

```
$ docker network create observability 
```

Também é necessário criar a pasta **elasticsearch_data **no **fc2-observabilidade-elastic** na máquina local manualmente para evitar erro de permissionamento

```
$ mkdir elasticsearch_data
```

Na pasta **/beats/metric** execute o seguinte comando:

```
$ sudo chown root metricbeat.yml 
```

Caso ocorra o erro 

```
bootstrap check failure [1] of [1]: max virtual memory areas vm.max_map_count [65530] is too low, increase to at least [262144]
```

Execute o comando 

```
sysctl -w vm.max_map_count=262144
```

---

← [Iniciando com Elasticsearch e Kibana](../m02-elastic-stack/f309-m02-a06-iniciando-com-elasticsearch-e-kibana.md) · [Visão geral do Kibana](../m02-elastic-stack/f309-m02-a08-visao-geral-do-kibana.md) →
