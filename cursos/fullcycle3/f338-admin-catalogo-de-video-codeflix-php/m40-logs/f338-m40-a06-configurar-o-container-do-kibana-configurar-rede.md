---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Logs"
aula: 6
titulo: "Configurar o container do kibana configurar rede e armazenamento"
duracao: "02:39"
status: transcrita
conteudo_id: 10368
video_id: "e154b573-4ab3-43f4-bf12-69fb35fe505b"
temas: []
---

# Configurar o container do kibana configurar rede e armazenamento

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Logs](f338-m40-logs.md)

← [Criar container do logstash e arquivo de configuração](../m40-logs/f338-m40-a05-criar-container-do-logstash-e-arquivo-de.md) · [Subindo containers da stack elk](../m40-logs/f338-m40-a07-subindo-containers-da-stack-elk.md) →

## Transcrição

**[00:00]** O próximo passo agora é configurar o nosso container do nosso serviço container do Kibana Vamos criar ele aqui Kibana E aqui eu colo as configurações Então basicamente eu estou utilizando a imagem oficial do Kibana Veja que eu estou utilizando a mesma versão aqui Eu confesso que eu não sei se a versão mais recente do Kibana vai dar certo ou com outras imagens do Elasticsearch por exemplo que é o que eu vou integrar aqui Então na dúvida utilize este aqui que eu tenho mais conforto Vou dar o nome para o container também Beleza Estou falando para iniciar sempre Aqui eu vou expor a porta 5601 Que é onde a gente vai conseguir acessar Para ver justamente os gráficos Enfim Environment Isso que é bem importante A gente precisa passar essa environment aqui Chamada Elasticsearch URL Passando exatamente qual que é o nome do nosso container Que está rodando o Elasticsearch Qual que é o nome do nosso container Elasticsearch E qual porta eu vou utilizar A 9200 que é essa daqui que a gente está expondo No caso aqui é a comunicação interna Mas é importante passar isso aqui de qualquer forma Anyway passa isso daqui E eu estou falando que ele depende do nosso container Do Elasticsearch E também está na mesma rede Veja que aqui o nosso Elasticsearch Ponto importante A gente está utilizando esse volume Para mapear esse volume em nossas configurações Vamos clicar aqui em nossos volumes Volumes Vamos ter a nossa Elasticsearch data E só isso

**[01:40]** E agora a gente tem que mapear a nossa rede também Nossas Networks Nossa ELK E apenas isso Não tem bridge nem nada do tipo Só escrever ok para nossos containers conseguirem comunicar um com o outro Um ponto interessante aqui É que se eu jogasse Esses nossos containers aqui na mesma rede Justamente naquela mesma rede Da nossa aplicação Eu poderia comunicar de uma forma mais fácil Mas eu vou trabalhar nesse cenário Imaginando que vai ter um cluster Depois pensando na questão de infra Que vai rodar justamente o nosso ELK Que é o que faz mais sentido Então eu vou trabalhar de forma independente Para que a comunicação fique mais complexa Então a gente vai entender isso Ao longo do nosso curso aqui Ao longo desse módulo especificamente Então eu acho que a configuração é isso E na próxima aula então Vou deixar uma aula específica só para subir isso daqui A gente vai subir e fazer um teste Para ver se as coisas realmente estão funcionando certinho Então é isso aí e bora para a nossa próxima aula

---

← [Criar container do logstash e arquivo de configuração](../m40-logs/f338-m40-a05-criar-container-do-logstash-e-arquivo-de.md) · [Subindo containers da stack elk](../m40-logs/f338-m40-a07-subindo-containers-da-stack-elk.md) →
