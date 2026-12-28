---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Kong API Gateway"
aula: 5
titulo: "Konga"
duracao: "10:27"
status: transcrita
conteudo_id: 8283
video_id: "a88d339b-99a3-44dc-8dc7-b9810f284a27"
temas: []
---

# Konga

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Kong API Gateway](f307-m03-kong-api-gateway.md)

← [Docker Compose](../m03-kong-api-gateway/f307-m03-a04-docker-compose.md) · [Serviços](../m03-kong-api-gateway/f307-m03-a06-servicos.md) →

## Transcrição

**[00:00]** Bom pessoal, na aula anterior a gente viu um pouco sobre o After Composer, a gente viu como que a gente vai estruturar o nosso runtime local aqui, agora a gente vai falar um pouco sobre o Conga. O que é o Conga? O Conga é um projeto open source que oferece uma interface administrativa por Conga API Gateway. Isso é bem legal porque o Conga tem algumas maneiras de você configurar ele usando um arquivo lá, estático, com algumas configurações, ele também permite que você faça a organização e configuração do Conga via PayRest, o Conga tem uma PayRest na porta administrativa, que a gente viu lá no 8.001, mas tudo isso você não tem em uma interface visual, isso você faz via alívio de comando ou chamando a PayRest.

**[00:50]** Então o Conga surgiu como uma solução para o problema, para que você configure o Conga de uma maneira um pouco mais intuitiva e mais fácil, então o Conga é uma interface administrativa para o Conga API Gateway, além disso ele tem mais features, ele tem controle do usuário, você pode colocar usuários lá na plataforma e tudo mais, e ele permite que você veja visualizações cosméticas das instâncias do Conga, uma parte importante é que ele gerencia mais de um Conga. Então vamos dar uma olhada primeiro no portal, ele fala que essa carinha do Conga é mais do que uma visualização do Conga, é mais de uma ferramenta do nicho, então ele tem algumas funcionalidades, esse aqui é o site e esse aqui é o GitHub da ferramenta, aqui tem o código-fonte, uma parte bastante importante que deve ser levada em consideração é que a ferramenta tem aqui as configurações, tudo mais, como você pode desenvolver, como você pode trabalhar com o Conga, e mais importante que isso é o licenciamento, então é licença do tipo MRT, que significa que a gente não tem nenhuma restrição de uso em ambiente comercial, então isso é bem importante para a gente analisar as ferramentas, então o Conga é uma ferramenta de visualização e de configuração do Conga API Gateway, é importante que você entenda também que ele faz essa configuração via a API administrativa

**[02:33]** do Conga, ele vai lá e chama o API REST lá do Conga para fazer essa configuração. Então, sem mais delongas, a gente pode rodar aqui o nosso Docker Compose, deixa eu ver aqui onde eu estou, o Docker Compose está aqui, então vamos lá, eu estou na pasta do Docker Compose, então eu vou rodar a escada, eu vou passar aqui, Docker Compose, compose-f, cong, o meu arquivo de compose chama cong, underline compose, e eu quero subir, up, então isso vai fazer com que todo o nosso ambiente suba para começar a visualizar, então ele está começando a criar os containers aqui, então vai acontecer alguns problemas por conta que a migração vai tentar executar e o container não está pronto, nós provamos com isso porque a migração tenta executar novamente, então tudo vai funcionar certinho, ele tenta subir a configuração caso não consiga executar com sucesso, ele tenta mais algumas vezes, a gente definiu algumas falhas lá, então beleza, aqui os logs dos meus containers, então subiu todos os meus containers e vamos lá na parte administrativa aqui do cong, vamos fazer essa configuração aqui.

**[04:03]** Importante, a gente fez a exposição do conga na porta 13.37, então a gente vai ver como que isso aqui funciona, localhost 13.37, e beleza, aqui a gente já vai falar assim, cria o usuário, eu vou criar um usuário aqui usando admin, vou colocar aqui admin, o admin.com, isso não é importante, a gente não vai usar aqui para Android Produtivo e Desenvolvimento, então vou colocar um dummy aqui, vou colocar uma senha admin, na verdade eu vou colocar aqui um password sugerido pelo Google, então eu vou criar o admin aqui, vou fazer o update, criei o usuário, criei o usuário administrativo, agora eu vou fazer o login na plataforma, pronto.

**[04:54]** Eu estou dentro do conga, e que a gente falou, o conga é uma ferramenta que faz a administração do cong, nada mais justo do que cadastrar o cong que a gente vai fazer a administração. Então a primeira coisa que ele pede aqui para a gente, ele pede para a gente uma parte importante, nesse momento eu não coloquei nenhuma proteção na API administrativa do cong, também não é recomendado para ambientes produtivos, o ideal é que você faça, ou coloque uma credencial para acessar a sua API administrativa, você não quer que alguém não autorizado faça configurações do seu cong, e de novo aqui eu estou fazendo só para ambientes de desenvolvimento.

**[05:45]** Então sempre lembre para você fechar a API administrativa do cong, para que somente pessoas autorizadas façam a administração do cong, e acho que também é bastante importante elevar que é relevante que essa URL de API administrativa do cong, ela não deve ser exposta para fora da rede da sua empresa. Então essas APIs administrativas elas devem rodar em um ambiente protegido, por exemplo que requeira uma VPN, por exemplo, para você ter controle de segurança nas rotas administrativas. Lembre-se sempre de aplicar boas práticas para defender a sua API. Então a gente vai colocar aqui qual que é o endereço do cong que a gente quer administrar.

**[06:36]** Cong 2.8001, que é a porta administrativa. Uma parte importante, por que cong? Porque se você olhar aqui no nosso ambiente, quando o docker.google sobe, quando a gente coloca uma stack, todo o nome de container vira uma entrada de hostname dentro da rede congfc, que a gente está usando uma rede privada, preto e tech. Então cong, tudo que está aqui como nome de container vira uma entrada hostname. Então por isso que eu coloquei cong. Na verdade, qualquer container dessa rede que chamar por cong, vai chegar no cong. Eu preciso especificar a porta, no meu caso 8001 que é a administrativa, por isso cong.

**[07:26]** Porque todo o container aqui vira uma entrada DNS. Então vamos lá, local, o endereço dele é https://cong8000. Então vamos criar a conexão e pronto. O nó foi adicionado com sucesso. A parte importante, ele fala algumas configurações aqui, algumas métricas. Lembra que a gente falou sobre métricas? Ele tem informações aqui do cong, informações sobre os processos, sobre o banco de dados, informações da plataforma. Aqui tem usuários, se eu quiser criar mais usuários. De novo, isso é uma interface administrativa, então ele tem acesso a todas aquelas configurações.

**[08:14]** Conexões que estão ativas no cluster, algumas configurações aqui. Se você quiser fazer notificações por e-mail, enviar algumas notificações do cong, troca de rota, enfim. Que situações você vai receber, permissões do usuário e tudo mais. E aqui são os objetos do cong que a gente vai começar a entender daqui a pouco. Então, se a gente for ver, sério, se a gente não tem nenhum, a gente não tem nenhuma rota, nenhum consumidor, nenhum plugin, nenhum upstream e nenhum certificado. A gente não tem nada porque esse cong é um cong bem novo e que a gente vai começar a mexer nele agora. Então, aqui também tem a informação do banco, ele está reachable, foi encontrado, está tudo certo.

**[09:06]** Então, perceba que é muito simples de você administrar o cong. É via o conga, que é o projeto que dá essas características de administração mais fácil para o cong. E também permite que você até gere sim mais de um nó. Então, é isso que a gente tinha para falar do conga. A gente vai usar o conga para fazer essas configurações do cong. Depois, em um momento do curso, a gente vai fazer algumas configurações ali usando a PayRest. Também é importante você entender que tem essa opção e, em alguns casos, administração via PayRest favorece práticas de operação.

**[09:56]** Como, por exemplo, KitOps. Você também vai ver como configurar o cong via a PayRest. Por agora, eu gostaria de apresentar a ferramenta para você fazer o controle visual do seu cong. E poder ver as configurações, entender as configurações profundamente, de uma maneira mais fácil. Então, na próxima aula, a gente vai começar a introduzir os principais conceitos do cong e ver como isso funciona na prática. Então, até lá pessoal!

---

← [Docker Compose](../m03-kong-api-gateway/f307-m03-a04-docker-compose.md) · [Serviços](../m03-kong-api-gateway/f307-m03-a06-servicos.md) →
