---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Keycloak"
aula: 1
titulo: "Subir containers do keycloak"
duracao: "06:06"
status: transcrita
conteudo_id: 9580
video_id: "182f2b60-ca0a-434e-b54f-989d253c575f"
temas: []
---

# Subir containers do keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Keycloak](f338-m38-keycloak.md)

← [Conectar diretamente no service do rabbitmq](../m37-rabbitmq/f338-m37-a20-conectar-diretamente-no-service-do-rabbitmq.md) · [Principais recursos do keycloak](../m38-keycloak/f338-m38-a02-principais-recursos-do-keycloak.md) →

## Transcrição

**[00:00]** Então o que a gente vai fazer nessa aula aqui? Nós vamos simplesmente agora configurar o nosso container para rodar o keycloak. Da forma mais fácil da gente rodá-lo aqui, para a gente ter esse nosso serviço rodando, eu vou criar aqui um diretório, dentro a gente está colocando os outros projetos, aqui dentro de fullcycle, pode ser qualquer lugar mesmo, se você quiser armazenar, essa paixão fullcycle, aqui dentro eu vou criar um novo diretório, chamado, por exemplo, keycloak. Vou acessar o keycloak, vou abrir o universo code, vou de ponto, vou fechar o terminal aqui, e aqui dentro eu vou criar um arquivo chamado, docker-compose.yaml, vou passar aqui qual que é a versão, vou deixar com a versão 3, e aqui eu vou falar qual é o serviço que a gente vai ter, qual é o serviço que nós vamos ter aqui neste cara.

**[01:04]** Então eu vou ter o nosso serviço do keycloak, pode chamar de keycloak mesmo, ou de app, o nome que você quiser, keycloak-app, vai ser esse nome, qual imagem nós vamos utilizar? A imagem mais tradicional, eu vou trabalhar com o keycloak, essa aqui é do JBoss, se não me engano é essa mesmo, a gente confere, barra keycloak, e eu vou pegar a versão 16.1.1, vou pegar exatamente essa versão, vou conferir se é essa versão mesmo, vou abrir aqui, errado, JBoss, 1.404, o sinal está errado, vou pescar aqui por JBoss, keycloak, agora sim, em tags, eu quero essa versão aqui, a versão 16.1.1 também, eu sugiro que você trabalhe com essa mesma versão, para a gente não ter problema, deixa eu copiar aqui, JBoss, keycloak, coloca que é a versão certa, correto, e aqui eu fixei a versão, exatamente essa daqui, 16.1, sugiro que você faça o mesmo também, agora o que a gente precisa passar para essa imagem funcionar?

**[02:30]** você pode olhar a documentação dela, tem tudo lá documentado, a gente precisa passar aqui alguns environments, quais são os enviramentos que a gente precisa passar para lá? vou passar uma keycloak, keycloak, user, é o usuário, bastante importante aqui, é um usuário de admin, pode ser qualquer nome, errado, keycloak, user, keycloak, o próximo é a keycloak, password, uma também de admin, igual, um usuário admin, password admin, e por último eu vou passar aqui um dbvendor, esse vendor tem algumas opções, pode utilizar uma esquela, coisa do tipo, mas para ficar mais fácil aqui para a gente, a gente pode utilizar uma opção chamada H2, é tipo um SQLite da vida, e por último eu tenho que expor as portas, vou expor aqui a porta, por exemplo 8080, que é a porta que normalmente recomendo, vou expor na minha máquina o 8080,

**[04:10]** e vou expor a porta 8080 do container, as duas duplas para funcionar em todos os sistemas operacionais, e é bem simples, basicamente a gente só está subindo aqui o nosso serviço do keycloak app, a imagem, utilizamos justamente essa imagem do JBoss, keycloak nessa versão aqui, passa nas variáveis de ambiente, onde nós teremos aqui o nosso user, admin, password admin, e o db, e por último a gente depois a porta 8080, escutar a porta 8080 do container, vou dar um ctrl j aqui, no nosso terminal, e agora a gente roda um docker compose app-b, agora é simplesmente aguardar subir aqui, se tiver algum erro já fala aqui pra gente, docker ps, aqui todos os meus containers estão rodando, aqui o nosso JBoss, um docker compose ps, bonitinho, então agora, se eu acessar aqui, um local host 8080, host 8080, que é a porta que a gente se pôs lá, já vamos acessar aqui o nosso keycloak, essa aqui é a tela inicial do keycloak, então o que você pode fazer, tem alguma documentação aqui que eu sugiro que você dá uma olhada depois, dentro das opções aqui, a gente vai ver que em administração consola, aqui vai pedir agora o nosso usuário e senha, que vai ser o admin, a senha admin também,

**[05:52]** e estamos dentro do nosso painel do keycloak, e aqui agora a gente pode utilizar ele a vontade, eu vou finalizar essa aula aqui, e na próxima vou explicar um pouquinho mais dos detalhes desse painel, é bem importante você estar bem familiarizado com esses conceitos aqui.

---

← [Conectar diretamente no service do rabbitmq](../m37-rabbitmq/f338-m37-a20-conectar-diretamente-no-service-do-rabbitmq.md) · [Principais recursos do keycloak](../m38-keycloak/f338-m38-a02-principais-recursos-do-keycloak.md) →
