---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Logs"
aula: 5
titulo: "Criar container do logstash e arquivo de configuração"
duracao: "04:03"
status: transcrita
conteudo_id: 10367
video_id: "3668b9e1-ee94-46e3-ba2d-f36d68b0178d"
temas: []
---

# Criar container do logstash e arquivo de configuração

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Logs](f338-m40-logs.md)

← [Criando container do elasticsearch](../m40-logs/f338-m40-a04-criando-container-do-elasticsearch.md) · [Configurar o container do kibana configurar rede e armazenamento](../m40-logs/f338-m40-a06-configurar-o-container-do-kibana-configurar-rede.md) →

## Transcrição

**[00:00]** O próximo passo agora é criar justamente o nosso container do lockstash Aqui na mesma linha, ou seja, no mesmo alinhamento aqui do lsqsearch Vou mostrar aqui o nosso lockstash Eu colo, sugiro também que você faça o mesmo para evitar erros E aqui eu vou explicar o que está acontecendo Então eu estou passando o lockstash, tu veja que eu estou fixando a tag Tendo a mesma versão aqui do lsqsearch Estou dando o nome para o container Aqui eu estou falando para ele estar no lsqsearch sempre Vou armazenar aqui os volumes Ou seja, eu vou aqui dentro de uma parada agora bem interessante Onde a gente vai criar um diretório para ter as configurações Onde a gente vai criar aqui todas as nossas configurações Tanto de entrada e saída Então lembra aquela parte que eu falei?

**[00:47]** Tem o nosso input, temos os nossos filters, o nosso output Então eu vou armazenar esses dados aqui E por último, eu estou simplesmente Por último não, o próximo passo Eu estou rodando um comando Depois em produção talvez você poderia até Trabalhar com, por exemplo, supervisor Então um container para ele Onde ele mandaria esse comando aqui sempre rodando Porque basicamente ele vai pegar o conteúdo Desse arquivo que a gente vai criar aqui dentro, desse diretório Chamado, por exemplo, lockstash.conf Vai ter todas as configurações e vai ficar rodando eles Aqui ele depende da nossa lsqsearch Que é o nome deste container daqui Então antes de subir o nosso lockstash Precisa subir o lsqsearch Aqui eu já estou expondo algumas portas Eu vou expor uma só para mostrar Uma porta que eu realmente preciso expor É essa 9600 Depois as outras são relacionadas A entrada de dados que a gente vai ter Eu vou explicar tudo isso também São variáveis de ambiente que ele precisa para funcionar Por isso eu super recomendo que você copie Para evitar erros, para não errar essas variáveis É uma coisa que está tudo na documentação também E por último, estar na mesma rede Esse ponto de estar na mesma rede é bem importante Para a gente conseguir fazer uma comunicação Mais fácil entre esses containers Ou seja, entre os nossos serviços Que é o lockstash e o lsqsearch E obviamente o kibana Então basicamente é isso daqui O que eu vou fazer também aqui Veja que a gente vai rodar aqui Um arquivo chamado lockstash.conf Que vai estar dentro de lockstash Que eu vou mapear para dentro deste diretório lockstash-tier Então o que eu vou fazer, eu vou criar esse arquivo Eu vou criar aqui o nosso lockstash Com o arquivo lockstash.conf Aqui Na rede do nosso projeto eu vou criar aqui O nosso direto lockstash

**[02:29]** E aqui dentro eu vou criar o nosso lockstash.conf Vai mapear para lá E aqui a gente vai colocar todas as nossas confurações Do lockstash Beleza? Vou só deixar aqui A entrada inicial Depois a gente trabalha nele Então só para deixar ele mais ou menos Desconfurado, o que a gente tem aqui? Aqui eu tenho meus inputs Basicamente é isso Eu tenho meus Filters Eu tenho meus outputs Eu tenho todos os outputs aqui Filters como eu disse a gente não vai utilizar Então eu posso remover aqui Para evitar algum tipo de problema E aqui eu vou definir quais são as entradas que vão ter No output eu já posso definir Por exemplo um spdout spdout E aí eu poderia aplicar mais alguns filtros aqui dentro do spdout Não filtros, mas configurações de como vai ser essa saída Formatações etc Por enquanto eu vou deixar apenas assim E basicamente é isso Então o que eu estou fazendo? Independente da entrada que eu tiver Depois a gente vai confurar uma a uma, seja vtp ou dp Seja através de log Enfim Nossa saída vai ser o spdout Ou seja, vai imprimir diretamente no terminal Isso vai ser importante para o nosso processo de desenvolvimento Para ver exatamente o que está acontecendo Entendeu?

**[03:49]** Então basicamente é isso E a gente vai evoluir esse arquivo aqui também Depois quando for ter outros tipos de entradas Para expor outros serviços Ou seja, outras formas de comunicação Com o Logstash Então por enquanto é isso e bora para a nossa próxima aula

---

← [Criando container do elasticsearch](../m40-logs/f338-m40-a04-criando-container-do-elasticsearch.md) · [Configurar o container do kibana configurar rede e armazenamento](../m40-logs/f338-m40-a06-configurar-o-container-do-kibana-configurar-rede.md) →
