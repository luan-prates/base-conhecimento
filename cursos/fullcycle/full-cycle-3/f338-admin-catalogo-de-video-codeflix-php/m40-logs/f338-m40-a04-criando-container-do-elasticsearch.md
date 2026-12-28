---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Logs"
aula: 4
titulo: "Criando container do elasticsearch"
duracao: "03:14"
status: transcrita
conteudo_id: 10366
video_id: "0711f2c2-cdc3-4c6a-8e30-afc3108d2dfc"
temas: []
---

# Criando container do elasticsearch

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Logs](f338-m40-logs.md)

← [Como o logstash funciona](../m40-logs/f338-m40-a03-como-o-logstash-funciona.md) · [Criar container do logstash e arquivo de configuração](../m40-logs/f338-m40-a05-criar-container-do-logstash-e-arquivo-de.md) →

## Transcrição

**[00:00]** Então agora a gente vai criar nossas microaulas onde eu vou subir o container para cada serviço que eu vou precisar. Então eu vou ter um container para o Lockstash, vou ter um container para o Elasticsearch e um container para o Kibana e ambos vão estar na mesma rede. Eu vou falar todos esses detalhes a partir de agora. Então eu estou com o meu terminal aqui aberto, vou entrar aqui onde está ficando o nosso progresso do curso. Então está ficando dentro de fullcycle e aqui dentro o próximo que é o diretório. Vou chamar de ELK, o Elasticsearch, Lockstash e Kibana, vou acessar o nosso ELK e vou abrir esse novo SCode. Então o primeiro que a gente vai fazer aqui é criar o nosso Docker Compose.

**[00:50]** Docker Compose, IAML. Então eu vou desletar a versão e nada, é tudo o que a gente já está acostumado a fazer, só dar um zoom aqui para melhorar a visão para vocês. Então versão, vou utilizar a versão 3 e aqui o que a gente quer é subir nossos services. Então quais serviços nós vamos ter? Vamos ter esse primeiro serviço de Elasticsearch e aqui eu passo as configurações dele. Eu sei que muita gente não gosta que cola, mas eu super sugiro, por mais que eu faça isso daqui agora, consultando o próprio Docker Compose, ou seja, a própria documentação do Elasticsearch, eu super recomendo que você não digite linha por linha. Você simplesmente também vai lá no GitHub oficial do curso e simplesmente copia e cola para evitar problemas.

**[01:41]** Porque, se você digitar aqui a chance de errar, por exemplo, essas variáveis de ambiente que precisa, esse environment, a chance de errar isso é gigantesca. Então o que a gente está fazendo? Estou utilizando o Elasticsearch, vou acertando dessa versão aqui, 7.16.2. Se você quiser trabalhar com a versão mais atualizada, pode trabalhar, eu vou simplesmente utilizar essa versão aqui por conforto. São versões que eu já testei, que eu já utilizei em outros projetos, então eu tenho garantia que vai dar certo. Então, por conforto mesmo. Estou achando o nome do container, então basicamente, passando aqui o nome do container com Elasticsearch, vou lá para restartar sempre, estou armazenando o volume nos volumes de full do Docker, no Elasticsearch deira, e aqui onde fica os dados do Elasticsearch, que é bem importante, porque se eu reiniciar os containers, desligar a máquina, enfim, eu preciso que esses dados continuem armazenados, então eu não quero perder meus logs.

**[02:35]** Então, por conta disso, estou armazenando os volumes aqui. Aqui são as variáveis de ambiente que ele precisa, isso que é bem importante, sobre single node, por enquanto está ok. E eu preciso por essas duas portas, que é a 9200 e a 9300. Eu joguei lendo uma rede, um network, chamada ELK, daqui a pouco eu configuro ela. Então, o primeiro serviço que eu preciso é este. Eu vou pausar aqui, você copia, ou vai digitando aqui, mas com bastante atenção, eu sugiro que você copie, dê o GitHub, e depois a gente subiu os outros containers também. Eu vou subir um a um só para ficar mais fácil o entendimento de o que a gente está utilizando e qual passo a gente está dando. Então, vamos para a próxima aula.

---

← [Como o logstash funciona](../m40-logs/f338-m40-a03-como-o-logstash-funciona.md) · [Criar container do logstash e arquivo de configuração](../m40-logs/f338-m40-a05-criar-container-do-logstash-e-arquivo-de.md) →
