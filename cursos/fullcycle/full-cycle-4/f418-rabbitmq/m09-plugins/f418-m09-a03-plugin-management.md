---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Plugins"
aula: 3
titulo: "Plugin Management"
duracao: "05:54"
status: transcrita
conteudo_id: 16339
video_id: "b41091ed-e729-4571-b068-2b21523d1a06"
temas: []
---

# Plugin Management

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Plugins](f418-m09-plugins.md)

← [Habilitando e desabilitando plugins](../m09-plugins/f418-m09-a02-habilitando-e-desabilitando-plugins.md) · [Configuração de ambiente do capítulo para manipular os plugins](../m09-plugins/f418-m09-a04-configuracao-de-ambiente-do-capitulo-para.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre o plugin do ReptMQ Management, ou mais conhecido como Management Plugin. Talvez nós podemos subestimá-lo, porque no momento que você vai usando ele muito, parece até que ele já é algo nativo. Que apesar dele vir ali junto com o ReptMQ, numa instalação comum, ele pode não estar habilitado. Você pode pegar um ReptMQ comum e não ter nenhuma administração. Você pode até escolher uma outra administração. Mas o ponto é que esse plugin é essencial para o ReptMQ, porque ele não tem somente uma interface web que permite que você gerencie todo o ReptMQ, mas também ele habilita uma API Resting, permitindo que você faça chamadas ou que outros sistemas façam integração.

**[00:58]** Então, outros sistemas podem criar filas, exchanges, coletar dados, fazer administração em termos de criar usuário, criar permissões. Então, esse plugin aqui é algo básico. Imaginando que nós podemos ter um cluster com múltiplos nós, não é necessário que você ative o management em todos os nós. Você pode ativar em um ou apenas em algum deles, porque se você tem um cluster, ele vai conseguir enxergar, mesmo que você está habilitado somente em um lugar, ele enxerga todos os outros. No caso do curso, nós pegamos já por padrão essa imagem, que você pode usar aí na sua infraestrutura, mas tem aquelas imagens que ele não vem também. Então, só para poder recapitular, que nós podemos fazer aqui um ReptMQ plugins list, ele vai estar presente aqui, nós podemos, se você não tem ele habilitado, pode fazer ReptMQ management com esse underscore aqui no meio, usando ali o Enable, né?

**[02:08]** O WrappedMQ traz plugins, Enable WrappedMQ Management. Nós já vimos muito isso aqui no curso. Não convém nem ficar mostrando muito dessa ferramenta, porque nós já vimos aqui a parte de overview e as informações de monitoramento, a parte de conexões de canais, exchanges, queues e streams a parte administrativa é uma parte que nós não vimos muito mas ela serve ali para poder fazer informações gerenciais criar usuários e outras coisas também e esse stream connections vai ser habilitado caso você tenha a parte de Strings habilitada. Muitos outros plugins vão acabar tendo uma conexão com o Management, no caso do String é um deles.

**[02:59]** Aí você pode ter mais abas funcionando juntamente com as outras. A questão também é que nós temos uma API REST, e eu vou mostrar aqui um uso dela. Tem aqui um endpoint que faz a chamada, está vendo a porta? 15672 barra API. Uma vez que você tem o management habilitado, tem esse endereço aqui com... Depois eu vou mostrar na documentação onde você pode pesquisar todos os endpoints da API. Uma vez que você tem o management habilitado, tem esse endereço aqui com, depois eu vou mostrar na documentação onde você pode pesquisar todos os endpoints da API. Mas esse get para a barra queues vai listar todas as filas. Então, eu não tenho nenhuma fila no momento. Ok, então vamos criar uma fila de teste só para ter uma pequena fila. Por incrível que pareça parece que o meu browser travou ou aconteceu alguma coisa, acho que agora vai então aqui agora na hora que nós consultarmos, e até legal para poder estudar também porque olha quantas informações estão por trás ali de uma fila então a fila clássica, cadê o nome dela? Nome test. Aqui nós temos a parte da API. Na verdade, eu estou com o endereço, achei que eu estava aqui no browser.

**[04:21]** Vou jogá-lo para cá. Está a referência. Então, tem todos esses endpoints aqui do lado. É muita coisa. Podemos listar nós, listar filas, ver as feature flags, criar filas, administrar tudo o que você imaginar. que você imaginar. Temos aí um bom uso das APIs, alguns end tinha uma outra versão, mas aquele Stream Connections que estava aqui se você fizer uma chamada para esse endpoint vai funcionar obviamente se você tiver o Stream Management ativo.

**[05:16]** Então alguns tem que estar o Management e o específico ali para poder fazer o funcionamento. Então isso aqui é muito usado por outras aplicações. Se você tem uma outra aplicação de monitoramento, pode ser que ela se conecte diretamente com até um plugin, o ReptMQ, mas ela pode exigir que você tenha um management ativo. Ela fica fazendo as chamadas para esses endpoints para poder lhe dar todas as informações pertinentes. Então, esse aqui é o nosso plugin mais conhecido que nós brincamos com ele durante todo o curso.

---

← [Habilitando e desabilitando plugins](../m09-plugins/f418-m09-a02-habilitando-e-desabilitando-plugins.md) · [Configuração de ambiente do capítulo para manipular os plugins](../m09-plugins/f418-m09-a04-configuracao-de-ambiente-do-capitulo-para.md) →
