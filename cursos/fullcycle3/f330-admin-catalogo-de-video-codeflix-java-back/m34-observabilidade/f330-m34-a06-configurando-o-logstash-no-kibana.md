---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Observabilidade"
aula: 6
titulo: "Configurando o logstash no kibana"
duracao: "04:14"
status: transcrita
conteudo_id: 10722
video_id: "a8618dc6-bc84-4314-bdc9-43ad6a45fcdf"
temas: []
---

# Configurando o logstash no kibana

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Observabilidade](f330-m34-observabilidade.md)

← [Adicionando o filebeat](../m34-observabilidade/f330-m34-a05-adicionando-o-filebeat.md) · [Visualizando keyvalue pairs com kv filter do logstash](../m34-observabilidade/f330-m34-a07-visualizando-keyvalue-pairs-com-kv-filter-do.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai configurar para que apareçam aqui os logs da nossa aplicação dentro do Kibana. O que a gente precisa fazer? É muito simples, na verdade. A gente precisa vir aqui dentro de... vamos usar isso aqui, na verdade, indexPatterns do Kibana. A gente vai criar um novo indexPattern e a gente vai criar aqui, ó, logstash traço. Logstash traço asterisco. Só de fazer isso ele já vai identificar aqui e a gente precisa configurar um timestampField que é esse arroba timestamp aqui. Eu vou criar esse indexPattern, às vezes ele demora um pouquinho. Beleza, tá criado.

**[00:49]** Agora o que a gente vai fazer? Vamos abrir aqui a lateral, vamos vir aqui dentro de Analytics e Discover. Legal. Olha lá, dentro de Discover já apareceu o log aqui, ou seja, o Filebit já está funcionando obtendo logs de quem? ContainerName, AdminVideosApp. Só que a gente não está conseguindo ver direito muito bem. Então o que a gente tem que fazer? Vamos adicionar alguns fields aqui que a gente quer utilizar. Então vamos adicionar ContainerName, vamos adicionar Message e por enquanto acho que só. Na verdade a gente até pode, imaginando um cenário produtivo, você teria pelo menos, ó, na verdade o, cadê? Host, Host, Host, HostName, ContainerID, AgentID, ContainerName e o Message. Não seria nem o Host, não seria nem o AgentID, seria mais o HostID. Mas ok, ele não tem aqui agora. Não tem problema, esse também funciona, só para diferenciar de qual VM que está sendo executado, sendo puxado esse log, porque no caso você vai ter várias VMs, ou melhor, várias instâncias da sua aplicação rodando aí. Vamos fechar esse cara aqui e, na real, eu vou até tirar temporariamente esse AgentID porque ele está quebrando aqui, está me irritando. Então beleza. ContainerName, AdminVideosApp, Message que é basicamente o nosso log, a gente está

**[02:32]** conseguindo ver aqui todo o nosso log bonitamente e aqui a timeline de qual horário que ele pegou o log, que foi às 18h59. Então se a gente vier aqui, por exemplo, e der um refresh, ó, AdminVideosApp, e der um restart, ele vai reiniciar e vai começar a aparecer aqui, ó, vamos dar um refresh a cada 5 segundos, por exemplo, ó, já começou a pegar os logs do nosso novo refresh, aí, está vendo, ó, log de agora, atualizou, cada 5 segundos, ó, 5 segundos, atualizou de novo, restartou, a nossa aplicação já está de pé, se a gente vier aqui, ele vai dar 401, vamos fazer a autenticação e 200, ok. Então, ó, está funcionando, agora, ó o select aqui, e é isso, galera, é isso, basicamente a nossa Elastic Stack já está funcionando corretamente, obtendo o log dos containers, enviando para o Logstash, do Logstash fazendo a ingestão no Elasticsearch e a gente conseguindo visualizar esses caras a partir do Kibana, que maneiro, né, que maneiro, olha quantos containers tem aqui, já tem bastante coisa, né, ainda bem que eu tenho 32 GB de memória RAM, mas se você não tem, é complicado, né, então, ainda bem também por isso que eu separei bonitinho os Docker Compose Files aqui, é, para ficar separado e ser fácil de você rodar, né, dependendo do que você quer restar ou não. Então é isso, eu espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Adicionando o filebeat](../m34-observabilidade/f330-m34-a05-adicionando-o-filebeat.md) · [Visualizando keyvalue pairs com kv filter do logstash](../m34-observabilidade/f330-m34-a07-visualizando-keyvalue-pairs-com-kv-filter-do.md) →
