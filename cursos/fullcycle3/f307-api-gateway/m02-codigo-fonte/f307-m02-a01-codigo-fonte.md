---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Código-fonte"
aula: 1
titulo: "Código-fonte"
duracao: ""
status: material
conteudo_id: 9100
video_id: ""
temas: []
---

# Código-fonte

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Código-fonte](f307-m02-codigo-fonte.md)

← [Como escolher API Gateway](../m01-conceitos-basicos/f307-m01-a07-como-escolher-api-gateway.md) · [kong API Gateway](../m03-kong-api-gateway/f307-m03-a01-kong-api-gateway.md) →

Material: <https://github.com/devfullcycle/FC3-admin-catalogo-de-videos-api-gateway>

## Conteúdo do material

### Ambiente Kong API Gateway

Ambiente de execucao do Kong API Gateway usando ferramenta docker-compose

#### Ferramentas necessarias
* docker
* docker-compose
* editor *.yaml


#### Ferramentas que serao provisionadas usando o docker-compose
* Fluent-Bit
* Kibana
* ElasticSearch
* Jaeger
* Grafana
* Prometheus
* Prometheus Node Exporter

##### Arquivos de configuracao fluent-bit

Na pasta [fluent-bit](https://github.com/devfullcycle/FC3-admin-catalogo-de-videos-api-gateway/blob/HEAD/compose/fluent-bit) contem os arquivos necessarios para configuracao da ferramenta, o docker-compose utilizara esta pasta para montar as configuracoes


##### Arquivos de configuracao prometheus

Na pasta [prom-conf](https://github.com/devfullcycle/FC3-admin-catalogo-de-videos-api-gateway/blob/HEAD/compose/prom-conf) contem os arquivos necessarios para configuracao do prometheus, inclusive a configuracao de _scraping_ das metricas do Kong API Gateway


#### Rodando

Na pasta raiz do projeto voce pode executar

```shell
docker-compose -f compose/kong_compose.yml up -d
```

---

← [Como escolher API Gateway](../m01-conceitos-basicos/f307-m01-a07-como-escolher-api-gateway.md) · [kong API Gateway](../m03-kong-api-gateway/f307-m03-a01-kong-api-gateway.md) →
