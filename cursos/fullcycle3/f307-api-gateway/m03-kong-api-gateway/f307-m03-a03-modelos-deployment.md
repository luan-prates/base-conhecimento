---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Kong API Gateway"
aula: 3
titulo: "Modelos Deployment"
duracao: "07:53"
status: transcrita
conteudo_id: 8281
video_id: "b6a1fe55-fec1-49d7-bd80-6e88c50f4d9b"
temas: []
---

# Modelos Deployment

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Kong API Gateway](f307-m03-kong-api-gateway.md)

← [Subscriptions](../m03-kong-api-gateway/f307-m03-a02-subscriptions.md) · [Docker Compose](../m03-kong-api-gateway/f307-m03-a04-docker-compose.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente viu um pouco sobre os modelos de licenciamento do Kong. Agora a gente vai ver um pouco aqui das opções ou modelos de deployment que a gente pode usar o Kong API GIF. O primeiro fato importante que a gente tem que levar em consideração é que o Kong você pode fazer a execução dele usando dois módulos. O primeiro que é chamado DBless, ou Database Less, ou Stamped Data, em uma tradição literal aí. Você faz a declaração dele usando o YAML ou JSON e você monta esse arquivo e aponta no momento da execução, da subida do Kong, falando que o arquivo de configuração está aqui.

**[00:48]** Então, esse arquivo de configuração vai ter ali coisas como serviços que a gente vai ver daqui a pouco, como rotas, como configurações de plugins, todo o runtime do Kong. Então, a parte importante, o nó tem que ter um arquivo e esse arquivo tem a declaração do Kong para ele subir. Muito parecido com o que a gente fazia no Nginx, quem conhece o Nginx lembra de um arquivo de configuração do Nginx, você aponta lá no momento que o Nginx vai subir e fala meu arquivo de configuração está ali e o Nginx sobe as configurações. Esse modelo não precisa de banco de dados, então você não tem uma dependência externa. Uma vez que essa configuração é lida, ela fica na memória do Kong e o Kong usa isso para executar o roteamento e tudo mais.

**[01:40]** A parte importante é que isso, se você usar, por exemplo, de maneira distribuída, você pode ganhar um pouco de resiliência, uma vez que ele não tem uma dependência externa, ele não tem que acessar um banco de dados para fazer alguma tipo de configuração. Esse modelo acaba sendo mais fácil de ser gerenciado, porém, você sempre vai ter que rodar o Kong apontando para um arquivo de configuração. O outro modelo, outra opção do deployment é com um banco de dados. Os nós do Kong vão se conectar a um banco de dados e esse banco de dados tem as configurações do Kong. Então, você acaba usando um dos Kongs aqui como controle, ele vai receber as configurações e mandar para o Postgres ou Cassandra, só um ponto importante, na documentação a gente acha alguns pontos falando que o Cassandra é um banco de dados que não tem intenção de dar muito suporte, então é só atenção nesse ponto, eu sugiro que você utilize o Postgres, porque a documentação é mais abrangente e tudo mais.

**[02:53]** Então nessa configuração com um banco de dados, o Kong se conecta a um banco de dados para buscar as informações de rotas, plugins e serviços e quando você faz a configuração em algum NOC, via API administrativa, ele faz a escrita dessa configuração no banco de dados. Lembrando que quando você usa um banco de dados, você potencialmente tem uma chance de falha, porque existe uma dependência externa. Isso é um problema? Não. Principalmente nos modelos mais novos de Kong, utilizando o modelo chamado Hybrid, que a gente vai ver daqui a pouco, a escrita no banco de dados e a leitura no banco de dados é um pouco reduzida, porque o modelo de deployment fica um pouco usando a arquitetura contra o Plane e o Data Plane.

**[03:44]** Então, duas primeiras opções, esse é o primeiro elemento que a gente vai depurar, se você quer com banco de dados ou sem banco de dados, de acordo com as características do equipo, você pode escolher. O segundo ponto é você ter a ideia de deployment distribuído, o que é deployment distribuído? Você tem um Kong API Gateway, uma instância chamada de Control Plane, aqui você tem a API de administrativa exposta, ou seja, você vai realizar as configurações aqui, essas configurações vão ser escritas dentro do banco de dados e os outros nós de runtime, onde vai estar a disposição dos seus serviços, aqui vai estar as suas APIs, tanto aqui quanto aqui, porque estão dois nós diferentes, chamados de Data Plane, eles vão ler essas configurações do banco de dados.

**[04:44]** Então, uma vez que esse Data Plane sobe, no momento de subir, ele vai conectar o banco de dados, buscar as configurações, atualizar a memória do Kong lá e buscar e configurar o Kong. Aqui acontece a mesma coisa e de tempos em tempos a gente fez o refresh dessa informação. Então, isso é uma parte importante, o Kong Manager deve pôr, eles fazem parte aqui da subscrição Enterprise, então você teria que pagar para ter esses caras aqui. Então, esse é o primeiro modelo que você tem com os nós diferentes, um responsável por controlar as configurações e os outros por fazer o runtime das suas APIs, lembra sempre em nós diferentes, esse é o modelo distribuído, eles acessam o banco de dados.

**[05:36]** O outro modelo, que é o modelo recomendado, é o modelo de deployment híbrido, usando a ideia principalmente de Control Plane e Data Plane, presentes ali no Istio, por exemplo. A ideia dele é que você tenha um Control Plane que somente ele acesse o banco de dados, isso diminui consideravelmente no hit do banco de dados, a batida do banco de dados, se você perceber aqui, no modelo distribuído, todas as instâncias têm acesso direto ao banco de dados, o que não acontece no modelo híbrido, se você olhar aqui o Kong, as instâncias do Data Plane do Kong, elas acessam o Control Plane para receber as configurações. Lógico, aqui tem todo o modelo de criptografia e segurança, usando os certificados para garantir que é o Control Plane mesmo que está mandando, aliás o Kong é bastante rígido nas configurações de segurança, você pode configurar uma rigidez bem alta sobre essas comunicações para garantir que somente o Control Plane esteja mandando as configurações para os seus Data Planes.

**[06:43]** A diferença majoritária, e aqui o Devport e o Manage, a diferença majoritária aqui é, usando a arquitetura de Control Plane, onde só o Control Plane acessa o banco de dados, a gente tem um hit bem menor do banco de dados, o que permite com que a gente diminua o tamanho das nossas instâncias do banco, uma vez que somente o Control Plane acesse o banco de dados. É importante ressaltar que você não tem a figura única do Control Plane, você não tem uma única instância de Control Plane, isso daqui tem que ser reaplicado como o Data Plane do mesmo modelo, é a mesma ideia, serve a mesma ideia de manter a disponibilidade, eu preciso de mais de um Control Plane e eu preciso de mais de um Data Plane, lembrando que o Data Plane é onde faz a disposição das APIs.

**[07:37]** Bom pessoal, é isso que a gente tinha para falar sobre o modelo de arquitetura do Kong, no próximo vídeo a gente vai introduzir e explicar um pouco do Docker Compose para a gente começar a subir a nossa infraestrutura. Então, até lá pessoal.

---

← [Subscriptions](../m03-kong-api-gateway/f307-m03-a02-subscriptions.md) · [Docker Compose](../m03-kong-api-gateway/f307-m03-a04-docker-compose.md) →
