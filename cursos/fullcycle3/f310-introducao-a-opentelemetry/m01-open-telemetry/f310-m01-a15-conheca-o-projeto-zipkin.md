---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Introdução a OpenTelemetry"
modulo: "Open Telemetry"
aula: 15
titulo: "Conheça o Projeto Zipkin"
duracao: ""
status: material
conteudo_id: 9820
video_id: ""
temas: []
---

# Conheça o Projeto Zipkin

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Introdução a OpenTelemetry](../f310-introducao-a-opentelemetry.md) › [Open Telemetry](f310-m01-open-telemetry.md)

← [Tracing na pratica com Zipkin](../m01-open-telemetry/f310-m01-a14-tracing-na-pratica-com-zipkin.md) · [Principais repositórios](../m01-open-telemetry/f310-m01-a16-principais-repositorios.md) →

Material: <https://zipkin.io/>

## Conteúdo do material

OpenZipkin · A distributed tracing system            











####  Zipkin  

Zipkin is a distributed tracing system. It helps gather timing data needed to troubleshoot latency problems in service architectures. Features include both the collection and lookup of this data. 

If you have a trace ID in a log file, you can jump directly to it. Otherwise, you can query based on attributes such as service, operation name, tags and duration. Some interesting data will be summarized for you, such as the percentage of time spent in a service, and whether or not operations failed. 



The Zipkin UI also presents a Dependency diagram showing how many traced requests went through each application. This can be helpful for identifying aggregate behavior including error paths or calls to deprecated services. 



Applications need to be “instrumented” to report trace data to Zipkin. This usually means configuration of a tracer or instrumentation library. The most popular ways to report data to Zipkin are via HTTP or Kafka, though many other options exist, such as Apache ActiveMQ, gRPC and RabbitMQ. The data served to the UI are stored in-memory, or persistently with a supported backend such as Apache Cassandra or Elasticsearch. 

##### Where to go next? 


- To try out Zipkin, check out our Quickstart guide 
- See if your platform has a tracer or instrumentation library 
- See if a server extension or alternative is relevant to your site. 
- Join the Zipkin Gitter chat channel 
- The source code is on GitHub as openzipkin/zipkin 
- Issues are also tracked on GitHub

---

← [Tracing na pratica com Zipkin](../m01-open-telemetry/f310-m01-a14-tracing-na-pratica-com-zipkin.md) · [Principais repositórios](../m01-open-telemetry/f310-m01-a16-principais-repositorios.md) →
