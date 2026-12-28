---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Kong API Gateway"
aula: 6
titulo: "Serviços"
duracao: "06:01"
status: transcrita
conteudo_id: 8284
video_id: "ed960647-a248-4c6b-9a42-bde7b2dfcd11"
temas: []
---

# Serviços

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Kong API Gateway](f307-m03-kong-api-gateway.md)

← [Konga](../m03-kong-api-gateway/f307-m03-a05-konga.md) · [Rotas](../m03-kong-api-gateway/f307-m03-a07-rotas.md) →

## Transcrição

**[00:00]** Bom pessoal, a gente viu um pouco do Cong, o que o Cong pode ajudar a gente, agora é hora de a gente entender os principais elementos de configuração do Cong, o API Gateway lá, então a gente vai entender os principais entidades ali, as principais entidades do Cong API Gateway e a gente vai começar pelos serviços. E o que significa um service no Cong, ou em português serviço? É uma entidade que representa uma API ou micro serviço upstream, um exemplo pode ser um micro serviço de transformação de dados ou uma API de cobrança, no nosso caso aqui a gente vai ter como exemplo de serviço, na verdade, o BEX, aquelas quatro aplicações linhas lá que a gente mostrou no Docker Compose, então só para a gente entender o contexto da execução do serviço, quando a gente fala de serviço do Cong, a gente está falando especificamente do upstream, é o seu back-end, é onde você faz a exposição da sua API lá, que vai ter por exemplo, barra API, barra BEX, então sempre lembre disso, é importante você ter isso mapeado na sua cabeça, que o upstream é sempre o seu back-end, é o seu micro serviço em Java, Go, Node ou qualquer outra linguagem, que tem uma API, que tem um path de API exposto lá, então o Cong aqui é o proxy, então a gente vai configurar o proxy para falar o caminho do upstream na rede, a gente precisa fazer essa configuração,

**[01:42]** então a gente vai fazer isso usando o Cong, então lembra que a gente falou no nosso Docker Compose que a gente tem alguns serviços lá, o Players, o Championships, o Match, o Batch, o BEX, nesse caso aqui a gente vai fazer a exposição da API de BEX, isso é importante, aqui tem uma API, um caminho de API que é API barra BEX, a gente vai fazer essa configuração, beleza, então a gente vai usar, lembra, assim como usamos o Cong, a gente vai usar o nome do container como hostname do upstream, então esse é o nosso upstream, o serviço de BEX, que está na porta 9999, então vamos lá usar o Cong para fazer essa configuração, então eu vou aqui no ícone da nuvem de serviços e vou colocar um novo serviço, eu vou chamar esse cara de BEX, vou chamar ele de BEX, vou colocar aqui o manifestão, serviço de apostas, vou colocar aqui, tags, eu vou colocar aqui, team, o tag é uma maneira de você organizar os seus endpoints no Cong, então eu vou colocar aqui, team BEX, o Walner, por exemplo, dessa API aqui, estou usando a tag para denotar a ideia de team aqui, aqui a URL, o URL do upstream e eu vou colocar isso daqui, o que

**[03:24]** eu vou colocar aqui, vou colocar o protocolo, vou usar HTTP, dois pontos barra barra, então protocolo BEX, lembra lá do nome do nosso container, hostname, porta 9999, então isso daqui, esse atributo URL é uma shorthand, para que você não precise fazer a configuração de protocolo host port, então eu vou fazer essa configuração aqui para ficar mais simples e a gente não tem que ficar informando esses atributos de maneira separada, eu quero usar o shorthand, HTTP, meu protocolo, serviço e porta, eu quero fazer retry, aqui eu tenho algumas configurações de timeout, lembra, a PNG é muito importante que você faça a configuração de timeout, eu quero timeout no meu caso aqui, eu quero no máximo, no máximo 2000 milissegundos, que seria dois segundos de timeout, tanto para connect, tempo de conexão do proxy para o upstream, quanto timeout de leitura e de escrita, quando as coisas são sucessivas, quando o tempo demora para fazer essas escritas e leituras, eu quero 2000 milissegundos ou dois segundos, eu quero controlar esses caras, então beleza, fiz a configuração, vou fazer a configuração do meu serviço, nome, descrição, tag, URL, porque eu estou me informando usando o shorthand, configurei o timeout e vou fazer a submissão

**[05:05]** desse cara, pronto, meu serviço foi criado, então o que significa isso? Significa que agora, eu fui usando o Kong API Gateway, eu fiz a informação do meu upstream, beleza, então o meu upstream está configurado, que é o serviço, significa que a gente pode fazer uma chamada lá? Ainda não, ainda não, a gente vai fazer daqui a pouco, porque no próximo vídeo a gente vai entender um pouco sobre rotas, mas por agora é importante a gente entender, quando a gente está falando de serviço, a gente está falando do objeto que tem a implementação do endpoint, beleza, então com o serviço pronto, no próximo vídeo a gente vai poder configurar a rota para ver tudo isso funcionando e a gente fazer a nossa primeira chamada no Kong API Gateway, então até lá pessoal.

---

← [Konga](../m03-kong-api-gateway/f307-m03-a05-konga.md) · [Rotas](../m03-kong-api-gateway/f307-m03-a07-rotas.md) →
