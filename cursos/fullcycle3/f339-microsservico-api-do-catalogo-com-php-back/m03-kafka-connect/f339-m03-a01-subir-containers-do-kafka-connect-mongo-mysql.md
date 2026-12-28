---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Kafka connect"
aula: 1
titulo: "Subir containers do kafka connect mongo mysql elasticsearch e kibana"
duracao: "05:52"
status: transcrita
conteudo_id: 10802
video_id: "28fd1b09-7f4b-4739-821b-215de690d3e9"
temas: []
---

# Subir containers do kafka connect mongo mysql elasticsearch e kibana

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Kafka connect](f339-m03-kafka-connect.md)

← [Código-fonte](../m02-codigo-fonte/f339-m02-a01-codigo-fonte.md) · [Replicando dados com o kafka connect](../m03-kafka-connect/f339-m03-a02-replicando-dados-com-o-kafka-connect.md) →

## Transcrição

**[00:00]** Então, para já começar com tudo, diretamente já com a mão na massa e fazendo algo prático, o que a gente vai fazer? Eu vou deixar esses arquivos aqui disponibilizados, por que que eu vou deixar eles disponibilizados para a gente não fazer linha por linha aqui? Porque como são muitos detalhes, assim a gente fazer um erro, ela é gigantesca e esses arquivos aqui, no momento que eu gravo esse vídeo, estão atualizados, então eu peguei a versão mais recente do Elasticsearch, do Kibana, enfim, é um setup extremamente atualizado que eu já validei e você pode simplesmente utilizar. Então, eu vou deixar isso aqui disponibilizado em uma branch, o repositório do curso, aqui no VS Code, e só vou mostrar aqui o que tem, basicamente. O que nós temos aqui? Nós temos um Docker Compose, que é o ponto mais importante, vou aumentar aqui o zoom, já melhorou.

**[00:46]** Então, aqui eu simplesmente tenho um banco de dados MySQL na versão 5.7, por que esse banco de dados é na versão 5.7, é exatamente a mesma versão que a gente utilizou no nosso outro microserviço. E o que muda desse cara aqui para aquele lá? Basicamente nada, o que muda aqui é que eu estou mapeando esses arquivos que estão no diretório ponto MySQL, para dentro das configurações do container deste nosso microserviço, deste nosso container do MySQL. Por que que isso é importante? Essas configurações que eu tenho aqui já estão tudo prontinho, tudo mastigadinho, você pode simplesmente pegar o mesmo banco de dados que tem lá, que faz mais sentido, e pega essas configurações, por que essas configurações aqui, elas garantem que esse banco de dados vai salvar os dados em binário, que é o que a gente precisa para o Kafka Connect conseguir se conectar com esse banco de dados.

**[01:36]** Sem isso não vai funcionar, às vezes você tem um banco de dados rodando perfeitinho, mas por não salvar os dados em modo binário, ele não vai conseguir se conectar. Então, um detalhe que às vezes você perderia horas, dias, semanas, para tentar entender por que que o Kafka Connect não consegue pegar os dados, e na realidade é um detalhe muito simples. Por essa razão, são configurações bem tranquilas, bem de full, temos aqui o Zookeeper, são ferramentas que eu acredito que você já viu em outros módulos aqui da Full Cycle, temos aqui o Kafka, pegando a versão mais recente, com todas as informações de full, o Control Center, a gente vai entendendo aos poucos, essas ferramentas aqui são muitas ferramentas. Temos o Kafka Connect, que é justamente o que a gente precisa para conectar nos nossos serviços, tanto para conectar no próprio MySQL, para conectar também, olha aqui embaixo, tem as configurações aqui, é o que importa que eu queria mostrar.

**[02:34]** Aqui é o que realmente importa para a gente, e o restante aqui é tudo configuração de full, que você pega na própria documentação, nos exemplos que ele te dá, nos GitHub, enfim. Aqui eu tenho 3 conectores, um para o MySQL, já atualizado, tem aqui essa última versão do conector do MySQL, tem esse daqui do MongoDB, que eu vou deixar ele como bônus, porque eu vou pegar esses dados aqui, embora não está no escopo de pré-requisito do curso, como é algo bem simples, eu vou mostrar como bônus, algo extra aí, então eu também vou pegar os dados que estão no MySQL, vou replicar tanto no Elasticsearch, também vou deixar replicar no próprio MongoDB, só para a gente ter um outro nível de visualização. Então é um bônus à parte. Então, como eu vou conectar no Mongo, eu vou deixar aqui o Mongo e, obviamente, o Elasticsearch.

**[03:19]** O Kafka Connect me permite conectar com centenas de ferramentas, aí se você precisar de outras ferramentas, basta simplesmente colocar nessa seção aqui, o outro conector, e o restante estão configurações de full. Então, como eu vou utilizar o MongoDB, está aqui o MongoDB, com a versão dele, temos o Mongo Express, simplesmente para meter ali o painel para acessar o Mongo, temos, obviamente, o Elasticsearch, já tudo bonitinho, já o Elasticsearch aqui na última versão, que é bem importante para a gente, e aqui eu configurei também um password, esse password aqui também vai ser bem importante para a segurança do Elasticsearch, então isso aqui mudou todo o nosso jogo. Então é algo extra que eu acabei colocando aqui nesse container, esse Elasticsearch password, onde eu defini uma senha chamada de password, isso aqui vai contar muito ainda.

**[04:09]** E o Kibana, obviamente, é só para a gente ver os dados, então se eu quiser montar um gráfico, se eu quiser pegar os dados do Elasticsearch, a gente consegue, através do ciclo Kibana, eu consigo pegar esses dados, e consigo montar gráficos, enfim. Então esse daqui é o nosso setup, esse arquivo aqui vai estar disponível, basicamente é o que a gente precisa inicialmente. Embora ele pareça ser um arquivo complexo, grande, você vai ver que depois, conforme a gente ir utilizando, é algo bem simples na verdade. Então só para a gente começar a brincadeira, vou dar um ctrl-j, você pode vir aqui em terminal, abrir um novo terminal, com o comando j, vou entrar aqui no zoom, e aqui eu vou dar um docker com post, apt-v, para subir todos esses containers, ele vai subir aqui, obviamente, esses containers demoram um bom tempo até ficarem disponíveis, por exemplo, ele vai subir aqui, olha, sobe o nosso Kafka Connect, minha máquina inclusive, o cooler dela agora estava trabalhando bastante, porque como são containers com processos bem pesados, Kafka Connect é algo bem pesado, relativamente, então é comum, e demora a subir mesmo.

**[05:25]** Então por exemplo, se eu dar agora meu ctrl-center, não vai estar funcionando ainda, por mais que todos os meus containers estão ok, se eu dar um docker ps aqui, todos estarão up, ainda não vai estar disponível, então a gente tem que esperar sim um tempinho, até ele subir todos os serviços, especialmente do Elasticsearch, então tem um pouquinho de paciência agora. Então assim que todos os meus serviços estiverem disponíveis, aí eu volto aqui para a gente começar então a nossa brincadeira. É isso aí, e bora para a nossa próxima aula.

---

← [Código-fonte](../m02-codigo-fonte/f339-m02-a01-codigo-fonte.md) · [Replicando dados com o kafka connect](../m03-kafka-connect/f339-m03-a02-replicando-dados-com-o-kafka-connect.md) →
