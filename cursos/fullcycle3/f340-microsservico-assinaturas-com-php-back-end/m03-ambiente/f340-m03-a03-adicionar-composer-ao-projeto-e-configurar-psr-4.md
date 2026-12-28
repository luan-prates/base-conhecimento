---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Ambiente"
aula: 3
titulo: "Adicionar composer ao projeto e configurar psr 4"
duracao: "05:47"
status: transcrita
conteudo_id: 12760
video_id: "de2948e5-ca2e-4b5f-b79b-1c408b822cb5"
temas: []
---

# Adicionar composer ao projeto e configurar psr 4

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Ambiente](f340-m03-ambiente.md)

← [Configurar o nginx com php fpm](../m03-ambiente/f340-m03-a02-configurar-o-nginx-com-php-fpm.md) · [Instalar e configurar pest](../m03-ambiente/f340-m03-a04-instalar-e-configurar-pest.md) →

## Transcrição

**[00:00]** Então o próximo passo agora do nosso projeto é justamente adicionar o composer e trabalhar justamente com a PCR4, então vamos lá começar a nossa brincadeira. Então aqui eu vou acessar o nosso container app, docker compose exec nosso container app e vou acessar ele com o bash, estou lá dentro veja que eu estou com o usuário não sudo isso é importante para evitar erros de permissões e aqui a gente já pode começar a brincadeira eu tenho o composer aqui porque a gente adicionou o composer no nosso docker file e agora eu posso brincar com o composer, então vou dar um composer init, aqui ele pergunta qual que é o nosso vendor name, no caso pode chamar de por exemplo deve o cycle que é o nome do github, barra o nome do projeto, então agora eu vou chamar ele de o cycle 3 microservice composer typescript, poderia dar uma descrição, posso falar o que é o autor, meu nome e meu e-mail, beleza, mais informações pode achar de full, passar a licença, se eu quero colocar alguma dependência no nosso require ou por hora não, require deve também por hora também não, ele pergunta se eu quero trabalhar com, já defini aqui o nosso psr4, vou deixar que sim, ele vai tentar montar o conteúdo que está dentro de source, posso deixar montar dentro de source, vou deixar ele falar que é dentro de source core, aí aqui ele mostra

**[01:46]** o preview de como vai ficar o nosso composer.json, confirmo e vai lá, criado, confere aqui alguma coisa, beleza, certo, aqui eu vou chamar de core, meu name6 vai chamar core, e vai apontar para dentro de source core, maravilha, toda alteração que a gente faz aqui é importante ver aqui, ele pergunta se eu quero adicionar aqui no bitignore, o vendor, já adicionou, já adicionou aqui, bonitinho, o vendor, importante isso, posso adicionar aqui um .docker, não tem nenhum .docker para armazenar dados de banco de dados, nem tem banco de dados ainda, nem tem que se preocupar com questão de banco de dados ainda, e beleza, nosso autoload psr4, nosso namespace vccore que aponta para este diretório, então que agora eu já posso vir aqui, criar por exemplo um arquivo chamado example, defino o namespace dele que vai estar na raiz, eu simplesmente coloco core, o namespace core, class, tem que ser o mesmo nome do arquivo, e aqui eu vou ter uma função, public function index, que retorna uma string, eu faço um

**[03:35]** .example, beleza, defini aqui o nosso exemplo, e agora para trazer esse cara, a gente vem aqui no nosso document.root, que é justamente o ponto de partida do nosso projeto, nosso index, aqui eu faço um require const, vou pegar aqui do diretório atual, estou concatendo o nosso arquivo, vou pegar o nosso vendor, e carrego o arquivo autoload.php, todo vez que você for entrar no composer.json, vai ter um composer.amp.autoload.pronto, aqui eu incluo o nosso arquivo, e agora eu já posso utilizar, então por exemplo, recebe new example, deixa eu ver se o código importa para mim bonitinho, e agora eu posso ter aqui um echo, .example, e o nosso método que a gente definiu lá, chamado index, isso, perfeito.

**[04:53]** Testa aqui no navegador, opa, deu um erro aqui, require const, não conseguiu, ah, porque eu estou dentro de public, dentro de public, voltou um nível, vou aumentar o zoom aqui para mostrar o mensageiro, e ficou errado, dentro do diretório public, voltei um nível, e é isso, era isso, como eu voltei um nível, faltou ali uma contra barra, justamente para redução para venda, perfeito, então com isso, a gente já tem o nosso exemplo funcionando já com o APS-R4, a partir de agora a gente já pode pensar nas questões e estratégias do nosso projeto.

**[05:45]** É isso aí, e bora continuar.

---

← [Configurar o nginx com php fpm](../m03-ambiente/f340-m03-a02-configurar-o-nginx-com-php-fpm.md) · [Instalar e configurar pest](../m03-ambiente/f340-m03-a04-instalar-e-configurar-pest.md) →
